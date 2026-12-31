# b1_band.py : is the grey band in other ZTF exposures? all colours and both fields, within 12 nights of the two dates (at most 30 each side by even choice) and 40 others spread over 2018-2026. Measures: middle brightness in a 40x8 arcsec box at 129.667,+34.586 minus the sky, in counts, over its error
import csv,io,json,numpy as np; from astropy.io import fits; from astropy.wcs import WCS; from net import *
R=[r for r in csv.DictReader(open('raw/exposures.csv')) if r['infobits']=='0' and float(r['maglimit'])>19.5]; R.sort(key=lambda r:float(r['obsjd'])); t=np.array([float(r['obsjd']) for r in R]); S=set()
for a in(2458430.964,2458598.652):
    k=np.flatnonzero(abs(t-a)<12); S|=set(k[np.linspace(0,len(k)-1,min(30,len(k))).round().astype(int)])
S|=set(np.linspace(0,len(R)-1,40).round().astype(int)); r0,d0=129.667,34.586; out=[]
for i in sorted(S):
    r=R[i]; f=r['filefracday']; n=f"ztf_{f}_{int(r['field']):06d}_{r['filtercode']}_c{int(r['ccdid']):02d}_o_q{r['qid']}_sciimg.fits"; fn='raw/band/'+n
    if not (HERE/fn).exists(): time.sleep(.5)
    b=get(f"https://irsa.ipac.caltech.edu/ibe/data/ztf/products/sci/{f[:4]}/{f[4:8]}/{f[8:]}/{n}",{'center':f'{r0},{d0}','size':'90arcsec','gzip':'false'},fn,'ZTF, public today','cut-out for the band',tries=2)
    if not b: continue
    h=fits.open(io.BytesIO(b))[0]; im=h.data.astype(float); W=WCS(h.header); y,x=np.indices(im.shape); ra,de=W.all_pix2world(x,y,0); dx=(ra-r0)*np.cos(np.radians(d0))*3600; dy=(de-d0)*3600; B=(abs(dx)<20)&(abs(dy)<4); K=(abs(dx)<25)&(abs(dy)>12)&(abs(dy)<20)&(dy>0)
    if B.sum()<100 or K.sum()<100: continue
    q=1.4826*np.median(abs(im[K]-np.median(im[K]))); v=np.median(im[B])-np.median(im[K]); e=1.25*q*np.sqrt(1/B.sum()+1/K.sum()); out.append((r['obsdate'][:16],r['field'],r['filtercode'],float(r['exptime']),v,v/e)); print('%s field %s %s %ds band %+.1f counts, %.1f errors'%(*out[-1],),'<== BAND' if v/e>8 else '')
print('exposures',len(out),'with band',sum(o[5]>8 for o in out)); 
for F in sorted({o[1:3] for o in out}): q=[o for o in out if o[1:3]==F]; print(F,len(q),'with band',sum(o[5]>8 for o in q))
print('MB',total())
