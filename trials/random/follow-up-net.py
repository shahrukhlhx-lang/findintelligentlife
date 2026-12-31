# follow-up-net.py : asks an archive, keeps the raw answer in data/random/follow-up/raw, writes address, time, size and SHA-256 of each question (failures too) into queries.csv.
# Used by the other follow-up-*.py. A kept answer is read again, not asked again. MAST: at most ten questions, 10 seconds apart, stop at the first refusal.
import csv,hashlib,json,os,pathlib,time,urllib.request,urllib.parse,urllib.error
ROOT=pathlib.Path(__file__).resolve().parents[2]; H=ROOT/'data/random/follow-up'; R=H/'raw'; LOG=H/'queries.csv'; LAST={}
R.mkdir(parents=True,exist_ok=True)
def now(): return time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime())
def log(*r):
    new=not LOG.exists()
    with open(LOG,'a',newline='') as f:
        w=csv.writer(f)
        if new: w.writerow('time_utc,address,query,code,bytes,sha256,kept_as,note'.split(','))
        w.writerow(r)
def total(): return sum(f.stat().st_size for f in R.rglob('*') if f.is_file())
def get(url,name,params=None,post=False,rng=None,timeout=120,maxmb=40,tries=2,bad=None,quiet=False):
    p=R/name
    if p.exists(): return p.read_bytes()
    host=urllib.parse.urlparse(url).hostname; mast=host.endswith('stsci.edu')
    if mast:
        L=[r for r in csv.reader(open(LOG)) if 'stsci.edu' in r[1]] if LOG.exists() else []
        if len(L)>=10 or any(r[3] in('429','403','503') for r in L): print('MAST: limit reached, not asked'); return None
        tries=1
    if total()>198.5e6: print('200 MB limit'); return None
    qs=urllib.parse.urlencode(params or {}); hd={'User-Agent':'python-urllib'}
    if rng: hd['Range']=f'bytes={rng[0]}-{rng[1]}'
    for t in range(tries):
        w=(10 if mast else 1.5)-(time.time()-LAST.get(host,0))
        if w>0: time.sleep(w)
        u=now(); code='none'; b=b''; note=f'bytes {rng[0]}-{rng[1]}' if rng else ''
        try:
            q=urllib.request.Request(url if post or not qs else url+('&' if '?' in url else '?')+qs,data=qs.encode() if post else None,headers=hd)
            r=urllib.request.urlopen(q,timeout=timeout); code=r.status; n=int(r.headers.get('Content-Length') or 0)
            if n>maxmb*1e6: note+=f' refused by us, too big: {n}'; r.close(); log(u,url,json.dumps(params),code,0,'','',note); print(name,note); return None
            b=r.read()
        except urllib.error.HTTPError as e: code=e.code; b=e.read(); note+=' HTTP error '+b[:200].decode('utf8','replace').replace('\n',' ')
        except Exception as e: note+=' '+repr(e)[:150]
        LAST[host]=time.time(); ok=code in(200,206) and not(bad and bad(b))
        if ok: p.parent.mkdir(parents=True,exist_ok=True); p.write_bytes(b)
        elif code in(200,206): note+=' error text in the answer: '+b[:300].decode('utf8','replace').replace('\n',' ')
        log(u,url,json.dumps(params),code,len(b),hashlib.sha256(b).hexdigest() if b else '',str(p.relative_to(H)) if ok else '',note)
        if ok: return b
        if not quiet: print('FAILED',name,code,note[:400])
        if code in(400,404): break
    return None
err=lambda b:b'value="ERROR"' in b or b'<html' in b[:400].lower() or b'<?xml' in b[:30]
ESA='https://gea.esac.esa.int/tap-server/tap/sync'; IRSA='https://irsa.ipac.caltech.edu/TAP/sync'; DL='https://datalab.noirlab.edu/tap/sync'; SIM='https://simbad.cfa.harvard.edu/simbad/sim-tap/sync'; HEA='https://heasarc.gsfc.nasa.gov/xamin/vo/tap/sync'
def tap(u,name,q,**k):
    b=get(u,name,dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',QUERY=q),bad=err,**k); return None if b is None else b.decode('utf8','replace')
