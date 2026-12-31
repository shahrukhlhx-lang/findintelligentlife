# asks an archive (program of trials/random/follow-up-net.py); answers and log go to data/candidates/slow, limit 150 MB; an archive that refuses twice in a row is not asked again
import runpy,pathlib,csv,urllib.parse
D=pathlib.Path(__file__).resolve().parent; N=runpy.run_path(str(D.parent/'random/follow-up-net.py')); _get=N['get']; g=_get.__globals__; ROOT=N['ROOT']; g['H']=H=ROOT/'data/candidates/slow'; g['R']=R=H/'raw'; g['LOG']=LOG=H/'queries.csv'; R.mkdir(parents=True,exist_ok=True)
err,ESA,IRSA,total=N['err'],N['ESA'],N['IRSA'],N['total']
S={'A':dict(sid='140728898420995584',ra=43.6029274,de=36.8483,P=2.7097,z=ROOT/'data/random/s2/z_43.6029.csv',neo=ROOT/'data/random/s2/n.csv'),'B':dict(sid='2423782678018691712',ra=6.33235,de=-12.55082,P=.261837,z=ROOT/'data/random/s6/z_6.33235.csv',neo=ROOT/'data/random/s6/neo.csv')}
def get(url,name,params=None,**k):
    if (R/name).exists(): return (R/name).read_bytes()
    h=urllib.parse.urlparse(url).hostname
    if LOG.exists():
        L=[r for r in csv.DictReader(open(LOG)) if urllib.parse.urlparse(r['address']).hostname==h]
        if len(L)>1 and all(r['code'] not in('200','206') for r in L[-2:]): print(h,'refused twice, not asked:',name); return None
    if total()>148e6: print('150 MB limit'); return None
    k['tries']=1; return _get(url,name,params,**k)
def tap(u,name,q,**k):
    b=get(u,name,dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',QUERY=q),bad=err,**k); return None if b is None else b.decode('utf8','replace')
