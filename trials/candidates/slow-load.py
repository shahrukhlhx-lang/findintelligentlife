# ZTF curves of the comparison stars (12 object numbers per question), ours included, so that all come from one release
import runpy,pathlib,csv,io,sys; D=pathlib.Path(__file__).resolve().parent; N=runpy.run_path(str(D/'slow-net.py')); get,total=N['get'],N['total']
ids=[]
for r in csv.DictReader(open(D/'slow-comparison.csv')):
    for k in('of_g','of_r','oid_g','oid_r'):
        if r[k] not in ids: ids.append(r[k])
ids+=['653313100002302']
for k in range(0,len(ids),12):
    b=get('https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves',f'zc/{k:03d}.csv',[('ID',i) for i in ids[k:k+12]]+[('FORMAT','CSV'),('BAD_CATFLAGS_MASK','32768')],timeout=300)
    print(k,len(ids),len(b) if b else None,round(total()/1e6,1),flush=True)
    if b is None: break
