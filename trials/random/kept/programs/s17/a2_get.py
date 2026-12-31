# a2_get.py : picks 4+4+4 exposures (field 664, ccd 9, quadrant 1, r) evenly in time from the first, middle and last year, asks their size, loads the star lists (psfcat)
from net import *; import csv,json,numpy as np
R=[r for r in csv.DictReader(open('raw/exposures.csv')) if (r['field'],r['ccdid'],r['qid'],r['filtercode'])==('664','9','1','zr') and float(r['seeing'])<2.5 and float(r['maglimit'])>20.3 and r['infobits']=='0']
R.sort(key=lambda r:float(r['obsjd'])); t=np.array([float(r['obsjd']) for r in R]); print('good exposures',len(R),R[0]['obsdate'],R[-1]['obsdate']); P=[]
mid=(t[0]+t[-1])/2
for a,b in((t[0],t[0]+365),(mid-182,mid+182),(t[-1]-365,t[-1])):
    k=np.flatnonzero((t>=a)&(t<=b)); P+=[R[k[int(q)]] for q in np.linspace(0,len(k)-1,4).round()]
L=[]
for r in P:
    f=r['filefracday']; u=f"https://irsa.ipac.caltech.edu/ibe/data/ztf/products/sci/{f[:4]}/{f[4:8]}/{f[8:]}/ztf_{f}_000664_zr_c09_o_q1_psfcat.fits"
    q=urllib.request.Request(u,method='HEAD'); n=int(urllib.request.urlopen(q,timeout=60).headers['Content-Length']); print(r['obsdate'],r['seeing'],r['maglimit'],n)
    if n>4e6: print('too big, left out'); continue
    b=get(u,None,f'raw/cat/{f}.fits','ZTF, public today','star list of one exposure'); L.append(dict(jd=float(r['obsjd']),file=f'raw/cat/{f}.fits',seeing=r['seeing'],url=u,ok=bool(b)))
json.dump(L,open('epochs.json','w'),indent=1); print('MB',total())
