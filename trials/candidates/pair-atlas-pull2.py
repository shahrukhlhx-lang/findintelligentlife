# Asks ATLAS for the stars of pair-atlas-stars.csv ("reduced" images). The key comes from the Mac's keychain and is never printed.
# Sends coordinates and proper motions only. Short pieces: one request for each season window (changed plan of 1 January 2027). Can be started again: finished pieces are skipped.
# Use: pair-atlas-pull2.py <hours> <number of comparison stars>. "--stop-old" first takes back our own long requests that wait in the queue.
import csv,hashlib,json,pathlib,subprocess,sys,time,urllib.error,urllib.parse,urllib.request
D=pathlib.Path(__file__).parent; O=D.parents[1]/'data/candidates/pair/atlas'; O.mkdir(parents=True,exist_ok=True)
B='https://fallingstar-data.com/forcedphot'; EPOCH=2017.5 # year of the Gaia places
k=subprocess.run(['security','find-generic-password','-a','YOUR_ACCOUNT','-s','YOUR_ATLAS_KEY','-w'],capture_output=True,text=True)
if k.returncode: sys.exit('no key in the keychain')
HD={'Authorization':'Token '+k.stdout.strip(),'Accept':'application/json'}
class NoAuthRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,*a): return None
op=urllib.request.build_opener(NoAuthRedirect)
def ask(u,data=None,method=None):
    assert u.startswith(B+'/'),'other server'
    for n in range(20):
        try:
            with op.open(urllib.request.Request(u,urllib.parse.urlencode(data).encode() if data else None,HD,method=method),timeout=120) as r: return r.status,r.read()
        except urllib.error.HTTPError as e:
            if e.code!=429 and e.code<500: return e.code,e.read()[:300]
            w=e.headers.get('Retry-After','') ; time.sleep(int(w) if w.isdigit() else 30)
        except OSError: time.sleep(30)
    sys.exit('ATLAS did not answer 20 times; stopped')
import datetime
mjd=lambda y,m,d:(datetime.date(y,m,d)-datetime.date(1858,11,17)).days
WIN={y:(mjd(y,10 if y==2018 else 11,1),mjd(y+1,*{2018:(6,30),2021:(5,31)}.get(y,(3,31)))+1) for y in range(2018,2025)}
BAD={'5683296301698391040','5683367941752992768','5683367946048568960','5683372374159367936','5683373031289840256'} # a neighbour within 16 arcsec less than 2 mag fainter, by Gaia only
def there(i,y): f=O/(i+'.txt'); return (O/f'{i}_{y}.txt').exists() or f.exists() and float(f.read_text().split('\n')[-2].split()[0])>WIN[y][1]
S=[r for r in csv.DictReader(open(D/'pair-atlas-stars.csv')) if r['source_id'] not in BAD][:int(sys.argv[2])+1]; J=O/'pieces.json'; T=json.loads(J.read_text()) if J.exists() else {}; old=O/'open.json'; W=json.loads(old.read_text()) if old.exists() else {}
def save(name,x,i):
    (O/(name+'.txt')).write_bytes(x)
    with open(O/'queries.csv','a') as f: csv.writer(f).writerow([time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime()),B+'/queue/',name,len(x),hashlib.sha256(x).hexdigest()])
    print(time.strftime('%H:%M'),name,len(x),flush=True)
def poll(T,J):
    for i,u in list(T.items()):
        c,b=ask(u)
        if c!=200: print(i,'task answer',c,flush=True); T.pop(i); J.write_text(json.dumps(T)); continue
        a=json.loads(b)
        if not a['finishtimestamp']: continue
        if a['error_msg']: print(i,'error',a['error_msg'],flush=True); save(i,b'',i) if 'no data' in a['error_msg'].lower() else None; T.pop(i); J.write_text(json.dumps(T)); continue
        c,x=ask(a['result_url'])
        if c==200: save(i,x,i)
        else: print(i,'file answer',c,flush=True)
        T.pop(i); J.write_text(json.dumps(T)); time.sleep(1)
if '--stop-old' in sys.argv:
    for i,u in list(W.items()):
        a=json.loads(ask(u)[1])
        if a['finishtimestamp'] or a['queuepos'] is None: print(i,'runs or is finished, stays'); continue
        c,_=ask(u,method='DELETE'); print(i,'taken back, answer',c); W.pop(i); old.write_text(json.dumps(W))
end=time.time()+float(sys.argv[1])*3600
Q=[(r,y) for r in S for y in WIN if f"{r['source_id']}_{y}" not in T and not there(r['source_id'],y)]
print('pieces to ask',len(Q),flush=True)
for r,y in Q:
    q=dict(ra=r['ra'],dec=r['dec'],mjd_min=WIN[y][0],mjd_max=WIN[y][1],use_reduced='true',send_email='false',radec_epoch_year=EPOCH,propermotion_ra=r['pmra'] or 0,propermotion_dec=r['pmdec'] or 0)
    c,b=ask(B+'/queue/',q)
    if c!=201: print('refused',c,b[:300],flush=True); break
    T[f"{r['source_id']}_{y}"]=json.loads(b)['url']; J.write_text(json.dumps(T)); time.sleep(1.5)
print('open now',len(T),flush=True)
while (T or W) and time.time()<end: time.sleep(90); poll(T,J); poll(W,old)
print('still open',len(T)+len(W))
