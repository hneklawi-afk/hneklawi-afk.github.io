"""Local-only HMI and independent, bounded telemetry delivery."""
import json, os, time, threading, queue
from pathlib import Path
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.request import Request, urlopen
from urllib.parse import urlencode
from dataclasses import asdict
from line import ProductionLine

ROOT = Path(__file__).parent
if (ROOT/'.env').exists():
    for row in (ROOT/'.env').read_text(encoding='utf-8-sig').splitlines():
        if '=' in row and not row.startswith('#'):
            k,v = row.split('=',1)
            os.environ.setdefault(k,v.strip())
env = os.environ
lock = threading.Lock()
line = ProductionLine()
samples = queue.Queue(30)
status = 'Off • no token' if not env.get('INFLUX_TOKEN') else 'Connecting'

class TelemetryWriter:
    fields = 'temperature state components rejected assembled scrap finished availability performance quality oee wip'.split()
    def write(self, snapshot, stamp):
        query = urlencode(dict(org=env['INFLUX_ORG'],bucket=env['INFLUX_BUCKET'],precision='ns'))
        fields = ','.join(k+'='+json.dumps(snapshot[k]) for k in self.fields)
        data = f'headset,line=L01 {fields} {stamp}'.encode()
        req = Request(env.get('INFLUX_URL','http://127.0.0.1:8086')+'/api/v2/write?'+query,
                      data,{'Authorization':'Token '+env['INFLUX_TOKEN'],'Content-Type':'text/plain'})
        with urlopen(req,timeout=3) as response:
            if response.status != 204:
                raise ValueError('Unexpected write response')

def deliver():
    global status
    writer = TelemetryWriter()
    while True:
        item = samples.get()
        try:
            writer.write(*item)
            status = 'Writing • HTTP 204'
        except Exception as exc:
            status = 'Write failed • '+type(exc).__name__

def clock():
    while True:
        time.sleep(1)
        with lock:
            line.tick()
            if env.get('INFLUX_TOKEN') and not samples.full():
                samples.put_nowait((line.snapshot(),time.time_ns()))

class Handler(BaseHTTPRequestHandler):
    def send(self,data,kind='application/json',code=200):
        self.send_response(code)
        self.send_header('Content-Type',kind+'; charset=utf-8')
        self.send_header('Cache-Control','no-store')
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        if self.path.split('?')[0] in ('/','/profile.html','/labs.html','/loss.js','/index.html','/app.js','/style.css','/game.html','/game1.html','/game2.html','/game3.html','/line.html','/homework.html','/docs.html','/versions.html','/battle.js','/Space-Battle.zip','/headset.svg','/space-battle/assets/spaceship_red.png','/space-battle/assets/spaceship_yellow.png','/site.css','/factory.js'):
            name = self.path.split('?')[0][1:] or 'line.html'
            kind = {'html':'text/html','js':'text/javascript','css':'text/css','zip':'application/zip','png':'image/png','svg':'image/svg+xml'}[name.split('.')[-1]]
            return self.send((ROOT/name).read_bytes(),kind)
        if self.path.startswith('/evidence/') and self.path[10:] in [p.name for p in (ROOT/'evidence').glob('*.png')]:
            return self.send((ROOT/self.path[1:]).read_bytes(),'image/png')
        with lock:
            if self.path == '/api':
                data = dict(line.snapshot(),telemetry=status)
            elif self.path == '/trace':
                data = dict(batch=line.batch,components=[asdict(p) for p in line.parts],
                            headsets=[asdict(b) for b in line.headsets])
            else:
                return self.send_error(404)
        self.send(json.dumps(data).encode())

    def do_POST(self):
        global line
        if self.path != '/api' or self.headers.get('X-Line') != '1':
            return self.send_error(403)
        try:
            size = int(self.headers.get('Content-Length',0))
            if not 0<size<=2048:
                raise ValueError('Invalid request size')
            body = json.loads(self.rfile.read(size))
            with lock:
                if body['action']=='reset' and not line.alarm:
                    line = ProductionLine(body['target'],body['seed'],body['rates'],body['assembly'])
                else:
                    line.command(body['action'])
                result = dict(line.snapshot(),telemetry=status)
            self.send(json.dumps(result).encode())
        except (KeyError,ValueError,TypeError) as error:
            self.send(json.dumps(dict(error=str(error))).encode(),code=400)

if __name__ == '__main__':
    httpd = ThreadingHTTPServer(('127.0.0.1',8765),Handler)
    for task in (clock,deliver):
        threading.Thread(target=task,daemon=True).start()
    print('Open http://127.0.0.1:8765')
    httpd.serve_forever()

