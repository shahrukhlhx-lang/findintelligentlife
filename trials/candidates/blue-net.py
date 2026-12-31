# asks an archive, keeps the raw answer in data/candidates/blue/raw, writes address, time, size and SHA-256 of each question (failures too) into queries.csv. Limit 150 MB. A kept answer is read again, not asked again.
import runpy,pathlib,csv,io
D=pathlib.Path(__file__).resolve().parent; N=runpy.run_path(str(D.parent/'random/follow-up-net.py')); get0=N['get']; g=get0.__globals__
g['H']=H=N['ROOT']/'data/candidates/blue'; g['R']=R=H/'raw'; g['LOG']=H/'queries.csv'; R.mkdir(parents=True,exist_ok=True)
total,err,ESA,DL,IRSA=N['total'],N['err'],N['ESA'],N['DL'],N['IRSA']; SIM=N['SIM']; VZ='https://vizier.idia.ac.za/viz-bin/asu-tsv'
def get(url,name,params=None,**k):
    if total()>148e6 and not (R/name).exists(): print('150 MB limit'); return None
    return get0(url,name,params,**k)
def tap(u,name,q,**k):
    b=get(u,name,dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',QUERY=q),bad=err,**k); return None if b is None else list(csv.DictReader(io.StringIO(b.decode('utf8','replace'))))
def viz(name,p,**k):
    import re
    b=get(VZ,'vz/'+name,p,**k)
    if b is None: return None
    out=[]
    for blk in re.split(r'(?m)^#Table\s',b.decode('utf8','replace'))[1:]:
        L=blk.split('\n'); t=L[0].split(':')[0].strip(); D_=[x for x in L[1:] if x and not x.startswith('#')]
        if len(D_)>3: h=[c.strip() for c in D_[0].split('\t')]; out+=[(t,dict(zip(h,[c.strip() for c in x.split('\t')]))) for x in D_[3:]]
    return out
