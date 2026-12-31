# Asks ATLAS for the stars of pair-atlas-stars.csv ("reduced" images). The key comes from the Mac's keychain and is never printed.
# Sends coordinates and proper motions only. At most 8 open tasks. Can be started again: finished stars are skipped.
import csv,hashlib,json,pathlib,subprocess,sys,time,urllib.error,urllib.parse,urllib.request
D=pathlib.Path(__file__).parent; O=D.parents[1]/'data/candidates/pair/atlas'; O.mkdir(parents=True,exist_ok=True)
B='https://fallingstar-data.com/forcedphot'; EPOCH=float(sys.argv[1]) # year of the Gaia places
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
S=[r for r in csv.DictReader(open(D/'pair-atlas-stars.csv')) if not (O/(r['source_id']+'.txt')).exists()]; J=O/'open.json'; T=json.loads(J.read_text()) if J.exists() else {}
Q=[r for r in S if r['source_id'] not in T]; end=time.time()+float(sys.argv[2])*3600 if len(sys.argv)>2 else 9e99
while (Q or T) and time.time()<end:
    while Q and len(T)<8:
        r=Q.pop(0); q=dict(ra=r['ra'],dec=r['dec'],mjd_min=57966,use_reduced='true',send_email='false',radec_epoch_year=EPOCH,propermotion_ra=r['pmra'] or 0,propermotion_dec=r['pmdec'] or 0)
        c,b=ask(B+'/queue/',q)
        if c!=201: sys.exit(f'refused {c} {b[:300]}')
        T[r['source_id']]=json.loads(b)['url']; J.write_text(json.dumps(T))
    time.sleep(20)
    for i,u in list(T.items()):
        c,b=ask(u)
        if c!=200: print(i,'task answer',c); T.pop(i); continue
        a=json.loads(b)
        if not a['finishtimestamp']: continue
        if a['error_msg']: print(i,'error',a['error_msg']); T.pop(i); J.write_text(json.dumps(T)); continue
        c,x=ask(a['result_url'])
        if c!=200: print(i,'file answer',c); T.pop(i); continue
        (O/(i+'.txt')).write_bytes(x)
        with open(O/'queries.csv','a') as f: csv.writer(f).writerow([time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime()),B+'/queue/',i,len(x),hashlib.sha256(x).hexdigest()])
        T.pop(i); J.write_text(json.dumps(T)); print(i,len(x),flush=True)
print('still open',len(T)+len(Q))
