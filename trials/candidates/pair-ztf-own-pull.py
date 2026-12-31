# Loads cut-outs of ZTF pictures and their masks (IRSA, public) for pair-ztf-own-plan.md. Coordinates only. Three at a time; waits when the archive says 503 (too busy).
import csv,pathlib,time,urllib.request,sys
from concurrent.futures import ThreadPoolExecutor
D=pathlib.Path(__file__).parent; O=D.parents[1]/'data/candidates/pair/ztfown'; O.mkdir(parents=True,exist_ok=True)
def one(a):
    x,k=a; f=x['filefracday']; b=f'ztf_{f}_000314_{x["filtercode"]}_c12_o_q2_'; o=O/(b+k+'.fits')
    for n in range(6):
        if o.exists() and o.stat().st_size>50000: return 0
        try: d=urllib.request.urlopen(f'https://irsa.ipac.caltech.edu/ibe/data/ztf/products/sci/{f[:4]}/{f[4:8]}/{f[8:]}/{b}{k}.fits?center=139.95098,-15.71917&size={sys.argv[1]}arcmin&gzip=false',timeout=90).read(); t=o.with_suffix('.part'); t.write_bytes(d); t.rename(o); return 0
        except OSError as e: print(getattr(e,'code',type(e).__name__),b+k,flush=True); time.sleep(6*(n+1))
    return 1
t=time.time(); L=[(x,k) for x in csv.DictReader(open(D/'pair-ztf-own-pictures.csv')) for k in('sciimg','mskimg')]
with ThreadPoolExecutor(3) as p: bad=sum(p.map(one,L))
print('missing',bad,'seconds',round(time.time()-t))
