# object list of the same field, chip and quadrant (no curves), then the comparison stars by the rule of the plan
import runpy,pathlib,csv,io,collections,numpy as np
N=runpy.run_path(str(pathlib.Path(__file__).with_name('pair-net.py'))); tap,IRSA,ROOT,H,RA,DE=[N[k] for k in('tap','IRSA','ROOT','H','RA','DE')]
Z=list(csv.DictReader(open(ROOT/'data/random/s4/z_139.9510.csv'))); c=collections.Counter((r['oid'],r['filtercode'],r['field'],r['ccdid'],r['qid']) for r in Z if int(r['catflags'])==0); print(c)
A={}
for (o,f,*_),n in c.items():
    if n<60: continue
    lo=o[:-8]+'00000000'; hi=o[:-8]+'99999999'
    a=tap(IRSA,f'obj_{o[:-8]}.csv',f"SELECT oid,ra,dec,filtercode,ngoodobsrel,medianmag,medmagerr,magrms FROM ztf_objects_dr24 WHERE oid BETWEEN {lo} AND {hi} AND ngoodobsrel>40",timeout=300)
    if not a: continue
    L=[{k:(v if k in('oid','filtercode') else float(v)) for k,v in r.items()} for r in csv.DictReader(io.StringIO(a))]; A[o]=L; print(o,len(L),[r for r in L if r['oid']==o])
import pickle; pickle.dump(A,open(H/'objects.pkl','wb'))
