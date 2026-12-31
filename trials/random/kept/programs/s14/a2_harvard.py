# a2_harvard.py : shot 14: which Harvard plates (DASCH DR7) cover this place? Open address, no account
import sys,json; sys.path.insert(0,'../s11'); from lib import *
u='https://api.starglass.cfa.harvard.edu/public/dasch/dr7/queryexps'; b=json.dumps(dict(ra_deg=132.5070,dec_deg=-64.0686)).encode(); L=W/'s14/queries.csv'
for t in range(3):
    now=time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime())
    try: r=urllib.request.urlopen(urllib.request.Request(u,data=b,headers=dict(UA,**{'Content-Type':'application/json'})),timeout=120); d=r.read(); c=r.status
    except urllib.error.HTTPError as e: d=b''; c='HTTP %d %s'%(e.code,e.read()[:150])
    except Exception as e: d=b''; c=str(e)[:100]
    csv.writer(L.open('a',newline='')).writerow((now,u,b.decode(),c,len(d),'','DASCH DR7','harvard_exps.json' if c==200 else '','')); print(c,len(d))
    if c==200: Path=W/'s14/harvard_exps.json'; Path.write_bytes(d); break
if d: j=json.loads(d); print(type(j),len(j)); print('\n'.join(map(str,j[:4])))
