"""Generate two concurrent 300-second synthetic histories. Run from repository root."""
import json, random, math, time, sys, base64
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from verify_live import request,env,urlencode
from concurrent.futures import ThreadPoolExecutor

end=int(time.time())
def produce(line):
    weights=[.85,.10,.05] if line=='A' else [.5,.2,.3]
    rng=random.Random(77)
    records=[]
    total=0
    for t in range(300):
        scheduled=120<=t<130 and line=='B'
        temp=60+5*math.sin(t/10)+rng.uniform(-.3,.3)
        if rng.random()<.4: total+=1
        state=rng.choices(['Productive','Standby','Unscheduled Downtime'],weights)[0]
        if scheduled:state='Scheduled Downtime'
        records.append(f'practice,line={line} temperature={temp},parts_total={total},scheduled={str(scheduled).lower()},state="{state}" {end-300+t}')
    url='http://127.0.0.1:8086/api/v2/write?'+urlencode(dict(org=env['INFLUX_ORG'],bucket=env['INFLUX_BUCKET'],precision='s'))
    request(url,'Token '+env['INFLUX_TOKEN'],'\n'.join(records).encode(),'text/plain')
with ThreadPoolExecutor(2) as pool:list(pool.map(produce,'AB'))
auth='Basic '+base64.b64encode(('admin:'+env['GRAFANA_PASSWORD']).encode()).decode()
api='http://127.0.0.1:3000/api/'
dash=json.loads(request(api+'dashboards/uid/practice-ab',auth))['dashboard']
for panel in dash['panels']:
    data={'from':str((end-300)*1000),'to':str(end*1000),'queries':panel['targets']}
    frames=json.loads(request(api+'ds/query',auth,json.dumps(data).encode()))['results']['A']['frames']
    values=frames[0]['data']['values'][-1]
    assert len(values)==300
    print(panel['title'],{s:values.count(s) for s in sorted(set(values))},'productive %',100*values.count('Productive')/300)
