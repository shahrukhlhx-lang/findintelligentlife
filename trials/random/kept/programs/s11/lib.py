"""lib.py: shared by shots 11 to 15. get() asks an archive, writes the raw answer untouched, and logs every try (also failures) in sNN/queries.csv."""
import urllib.request,urllib.parse,csv,time,pathlib,sys,hashlib
W=pathlib.Path('./data/random')
UA={'User-Agent':'python-urllib'}
def total(): return sum(int(r['bytes'] or 0) for n in range(11,16) if (W/f's{n}/queries.csv').exists() for r in csv.DictReader((W/f's{n}/queries.csv').open()))
def get(shot,url,out,params=None,release='',post=False,tries=3,timeout=120,cap=60e6,note=''):
    d=W/f's{shot}'; f=d/out; f.parent.mkdir(parents=True,exist_ok=True); L=d/'queries.csv'
    if f.exists(): return f
    q=urllib.parse.urlencode(params) if params else ''
    full=url if post or not q else url+('&' if '?' in url else '?')+q
    if not L.exists(): L.write_text('time_utc,address,query,answer_code,bytes,seconds,release,file,note\n')
    for t in range(tries):
        t0=time.time(); b=b''; now=time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime())
        try:
            r=urllib.request.urlopen(urllib.request.Request(full,data=q.encode() if post else None,headers=UA),timeout=timeout)
            n=int(r.headers.get('Content-Length') or 0)
            if n>cap or total()+n>250e6: code='too big, not loaded: %d'%n
            else:
                b=r.read(int(cap)+1); code=str(r.status)
                if len(b)>cap: code='cut at cap'
        except urllib.error.HTTPError as e: code='HTTP %d'%e.code; note=note+' | '+e.read()[:200].decode(errors='replace').replace('\n',' ')
        except Exception as e: code=type(e).__name__+' '+str(e)[:100]
        with L.open('a',newline='') as h: csv.writer(h).writerow((now,url,urllib.parse.unquote_plus(q),code,len(b),'%.1f'%(time.time()-t0),release,out if code=='200' else '',note.strip()))
        if code=='200': f.write_bytes(b); f.chmod(0o444); return f
        print('try',t+1,out,code,note[-200:],flush=True)
        if code.startswith('too big'): return None
        time.sleep(4)
    return None
SIM='https://simbad.cds.unistra.fr/simbad/sim-tap/sync'; IRSA='https://irsa.ipac.caltech.edu/TAP/sync'; GAIA='https://gea.esac.esa.int/tap-server/tap/sync'; VIZ='https://tapvizier.cds.unistra.fr/TAPVizieR/tap/sync'
def tap(shot,base,adql,out,release='',**k): return get(shot,base,out,dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',QUERY=adql),release=release,post=(base!=IRSA),**k)
