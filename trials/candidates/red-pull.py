# single DECam exposures (picture, weight, marks, star shape, brightness zero) as small cut-outs of 48 pixels = 12.6 arcsec, from the tarball service of the Legacy Surveys viewer.
# Comparison stars: the nearest ones of like brightness and redness; the choice does not look at green. 14 near R1, 26 near R2, 5 bright ones near R3 (planned 26, 26, 14; fewer to stay under 100 MB). The service gives error 500 for R1 and all places south of 80 arcsec north of it, where chip S30 is among the exposures; so R1 comparison stars are taken more than 100 arcsec north and R1 itself comes from whole chips (red-chips.py).
import runpy,pathlib,csv,numpy as np; D=pathlib.Path(__file__).resolve().parent; X=runpy.run_path(str(D/'red-net.py')); get,P=X['get'],X['P']
T=list(csv.DictReader(open(X['ROOT']/'data/random/s10/tr.csv'))); f=lambda k:np.array([float(x[k] or 'nan') for x in T]); ra,de,r,z=map(f,('ra','dec','mag_r','mag_z')); ok=np.array([x['type']=='PSF' and x['maskbits']=='0' for x in T]); C=[]
used=set()
for w,n in (('R1',14),('R2',26),('R3',5)):
    a,d=P[w]; h=np.hypot((ra-a)*np.cos(np.radians(d)),de-d)*3600; j=np.argmin(h); s=ok&(abs(z-z[j])<.75)&(abs(r-z-r[j]+z[j])<.5)&(h>2)&((de-d>100/3600)|(w!='R1'))
    q=[i for i in np.argsort(h) if s[i] and i not in used and min(np.hypot((ra[i]-b[0])*.555,de[i]-b[1])*3600 for b in P.values())>2][:n]; used|=set(q); print(w,len(q),'of',s.sum(),'farthest %.0f arcsec'%h[q[-1]]); C+=[(f'{w}c{k:02d}',ra[i],de[i],w) for k,i in enumerate(q)]
with open(D/'red-comparison.csv','w') as o: o.write('name,ra,dec,for\n'); [o.write('%s,%.6f,%.6f,%s\n'%c) for c in C]
for n,a,d,_ in [(w,*P[w],w) for w in ('R2','R3')]+C:
    b=get('https://www.legacysurvey.org/viewer/exposures-tgz/',f'tgz/{n}.tgz',dict(ra=f'{a:.6f}',dec=f'{d:.6f}',size=48,layer='ls-dr10-south'),timeout=200); print(n,None if b is None else len(b),flush=True)
