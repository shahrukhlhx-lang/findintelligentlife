# Loads ZTF's ready list of measured stars for each night of pair-ztf-own-pictures.csv (IRSA, public).
import csv,pathlib,time,urllib.request
D=pathlib.Path(__file__).parent; O=D.parents[1]/'data/candidates/pair/psfcat'; O.mkdir(parents=True,exist_ok=True); tot=bad=0
for x in list(csv.DictReader(open(D/'pair-ztf-own-pictures.csv')))[::-1]:
    f=x['filefracday']; o=O/f'ztf_{f}_{x["filtercode"]}_psfcat.fits'
    if o.exists(): continue
    for n in range(3):
        try: d=urllib.request.urlopen(f'https://irsa.ipac.caltech.edu/ibe/data/ztf/products/sci/{f[:4]}/{f[4:8]}/{f[8:]}/ztf_{f}_000314_{x["filtercode"]}_c12_o_q2_psfcat.fits',timeout=60).read(); o.write_bytes(d); tot+=len(d); break
        except OSError as e: print(f,getattr(e,'code',type(e).__name__),flush=True); time.sleep(4)
    else: bad+=1
    if bad>15: break
print('loaded MB',tot/1e6,'missing',bad)
