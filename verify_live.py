"""Read back recent samples directly and through all seven Grafana queries."""
import time, base64, json
from urllib.request import Request, urlopen
from urllib.parse import urlencode
from server import env, TelemetryWriter

def request(url, auth, body=None, media='application/json'):
    headers = {'Authorization': auth, 'Content-Type': media}
    with urlopen(Request(url,body,headers),timeout=15) as result:
        return result.read().decode()

if __name__ == '__main__':
    bucket = env['INFLUX_BUCKET']
    query = 'from(bucket: '+json.dumps(bucket)+') |> range(start: -2m) |> filter(fn: (r) => r._measurement == "headset") |> last()'
    csv = request(env.get('INFLUX_URL','http://127.0.0.1:8086')+'/api/v2/query?'+urlencode({'org':env['INFLUX_ORG']}),
                  'Token '+env['INFLUX_TOKEN'],query.encode(),'application/vnd.flux')
    for key in TelemetryWriter.fields:
        if ','+key+',' not in csv:
            raise RuntimeError('No recent field '+key)
    print('InfluxDB returned all fields')
    auth = 'Basic '+base64.b64encode(('admin:'+env['GRAFANA_PASSWORD']).encode()).decode()
    api = 'http://127.0.0.1:3000/api/'
    dash = json.loads(request(api+'dashboards/uid/headset-line',auth))['dashboard']
    if len(dash['panels'])!=7:
        raise RuntimeError('Expected seven panels')
    for panel in dash['panels']:
        now = int(time.time()*1000)
        data = {'from':str(now-120000),'to':str(now),'queries':panel['targets']}
        result = json.loads(request(api+'ds/query',auth,json.dumps(data).encode()))['results']['A']
        if result.get('error') or not any(any(f['data']['values']) for f in result.get('frames',[])):
            raise RuntimeError(panel['title']+' returned no data or an error')
        print('Grafana OK',panel['title'])
