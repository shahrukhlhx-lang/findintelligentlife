# second round: the same question program as follow-up-net.py, but answers and log go to data/random/follow-up2 (limit 200 MB); blocks kept in the first round are read again, not asked again
import runpy,pathlib
D=pathlib.Path(__file__).parent; N=runpy.run_path(str(D/'follow-up-net.py')); get0=N['get']; g=get0.__globals__; OLD=g['R']; g['H']=H=N['ROOT']/'data/random/follow-up2'; g['R']=R=H/'raw'; g['LOG']=H/'queries.csv'; R.mkdir(parents=True,exist_ok=True)
def total(): return sum(f.stat().st_size for f in R.rglob('*') if f.is_file())
def get(url,name,*a,**k): return (OLD/name).read_bytes() if (OLD/name).exists() else get0(url,name,*a,**k)
err,ESA,IRSA=N['err'],N['ESA'],N['IRSA']
def tap(u,name,q,**k):
    b=get(u,name,dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',QUERY=q),bad=err,**k); return None if b is None else b.decode('utf8','replace')
def store():
    G=runpy.run_path(str(D/'follow-up-gaia-store.py')); G['find'].__globals__['get']=get; return G
