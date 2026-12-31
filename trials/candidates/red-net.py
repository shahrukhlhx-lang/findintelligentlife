# asks an archive (program of trials/random/follow-up-net.py); answers and log go to data/candidates/red, limit 100 MB. A kept answer is read again, not asked again. An archive that refused twice is not asked again.
import runpy,pathlib,csv,io,re,urllib.parse
D=pathlib.Path(__file__).resolve().parent; N=runpy.run_path(str(D.parent/'random/follow-up-net.py')); get0=N['get']; g=get0.__globals__; ROOT=N['ROOT']
g['H']=H=ROOT/'data/candidates/red'; g['R']=R=H/'raw'; g['LOG']=LOG=H/'queries.csv'; R.mkdir(parents=True,exist_ok=True)
total,err,ESA,DL,IRSA,SIM=N['total'],N['err'],N['ESA'],N['DL'],N['IRSA'],N['SIM']; VZ='https://vizier.idia.ac.za/viz-bin/asu-tsv'
P={'R1':(297.0314051,-56.2560384),'R2':(296.8178806,-56.4660104),'R3':(296.8499403,-56.4388292)}
def get(url,name,params=None,**k):
    if (R/name).exists(): return (R/name).read_bytes()
    if total()>115.4e6: print('limit: 83 MB of the first part and 30 of the last'); return None
    h=urllib.parse.urlparse(url).hostname; L=[r for r in csv.reader(open(LOG)) if h in r[1]] if LOG.exists() else []
    if sum(r[3] in('403','429','503','none') for r in L)>=2: print(h,'refused twice, not asked'); return None
    return get0(url,name,params,**{'tries':1,**k})
def tap(u,name,q,**k):
    b=get(u,name,dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',QUERY=q),bad=err,**k); return None if b is None else list(csv.DictReader(io.StringIO(b.decode('utf8','replace'))))
def viz(name,p,**k):
    b=get(VZ,'vz/'+name,p,**k)
    if b is None: return None
    out=[]
    for blk in re.split(r'(?m)^#Table\s',b.decode('utf8','replace'))[1:]:
        L=blk.split('\n'); t=L[0].split(':')[0].strip(); d=[x for x in L[1:] if x and not x.startswith('#')]
        if len(d)>3: h=[c.strip() for c in d[0].split('\t')]; out+=[(t,dict(zip(h,[c.strip() for c in x.split('\t')]))) for x in d[3:]]
    return out
