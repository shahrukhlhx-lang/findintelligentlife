# asks an archive (program of trials/random/follow-up-net.py); answers and log go to data/candidates/pair, limit 200 MB
import runpy,pathlib
D=pathlib.Path(__file__).parent; N=runpy.run_path(str(D.parent/'random/follow-up-net.py')); get=N['get']; g=get.__globals__; g['H']=H=N['ROOT']/'data/candidates/pair'; g['R']=R=H/'raw'; g['LOG']=H/'queries.csv'; R.mkdir(parents=True,exist_ok=True)
err,ESA,IRSA,total=N['err'],N['ESA'],N['IRSA'],N['total']; ROOT=N['ROOT']; SID='5683319842414951936'; RA,DE=139.950981,-15.719165; P=1/0.1443035744878767; T0=2455197.5+2718.5792866244074-2400000.5; PH1,PH2=.14131139,.62258
def tap(u,name,q,**k):
    b=get(u,name,dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',QUERY=q),bad=err,**k); return None if b is None else b.decode('utf8','replace')
