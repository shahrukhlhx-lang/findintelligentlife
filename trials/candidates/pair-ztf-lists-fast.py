# The same lists as pair-ztf-lists-pull.py, two at a time (with four the archive answered 503, too busy), from the other end.
import csv,pathlib,time,urllib.request
from concurrent.futures import ThreadPoolExecutor
D=pathlib.Path(__file__).parent; O=D.parents[1]/'data/candidates/pair/psfcat'
def one(x):
    f=x['filefracday']; o=O/f'ztf_{f}_{x["filtercode"]}_psfcat.fits'
    for n in range(4):
        if o.exists(): return 0
        try: d=urllib.request.urlopen(f'https://irsa.ipac.caltech.edu/ibe/data/ztf/products/sci/{f[:4]}/{f[4:8]}/{f[8:]}/ztf_{f}_000314_{x["filtercode"]}_c12_o_q2_psfcat.fits',timeout=60).read(); t=o.with_suffix('.part'); t.write_bytes(d); t.rename(o); return 0
        except OSError as e: print(f,getattr(e,'code',type(e).__name__),flush=True); time.sleep(5*(n+1))
    return 1
t=time.time()
with ThreadPoolExecutor(2) as p: bad=sum(p.map(one,csv.DictReader(open(D/'pair-ztf-own-pictures.csv'))))
print('missing',bad,'seconds',round(time.time()-t))
