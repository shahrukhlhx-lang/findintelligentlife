# Step 1 of pair-place-plan.md: are there early and late nights with our star at the same place on the chip? Places and conditions only; no brightness is read or printed.
import csv,pathlib,runpy,io,contextlib,sys,warnings,numpy as np
from astropy.io import fits
from astropy.wcs import WCS
warnings.filterwarnings('ignore')
D=pathlib.Path(__file__).parent; Z=D.parents[1]/'data/candidates/pair/ztfown'; T=runpy.run_path(str(D/'pair-trend.py'),run_name='x') if False else None
sys.argv=['x']
with contextlib.redirect_stdout(io.StringIO()): Q=runpy.run_path(str(D/'pair-ztf-own-test.py'),run_name='x')
ecl,season=Q['ecl'],Q['season']; R=[]
for g in sorted(Z.glob('ztf_*_sciimg.fits')):
    p=g.name.split('_'); b=next(x for x in p if x in('zg','zr')); h=fits.open(g)[0]; x,y=WCS(h.header).all_world2pix(139.950981,-15.719165,0)
    t=h.header['OBSMJD'] if 'OBSMJD' in h.header else h.header['OBSJD']-2400000.5
    R.append([p[1],b,t,h.header['SEEING'],h.header['AIRMASS'],float(np.log10(np.nanmedian(h.data))),float(x)-h.header['CRPIX1'],float(y)-h.header['CRPIX2'],h.header.get('FLATFILE') or h.header.get('FLATCAL') or ''])
with open(D.parents[1]/'data/candidates/pair/places.csv','w') as f: w=csv.writer(f); w.writerow('picture band mjd seeing airmass logsky x y flat'.split()); w.writerows(R)
for b in('zg','zr'):
    A=np.array([r[2:8] for r in R if r[1]==b],float); t=A[:,0]; s=season(t); o=~ecl(t); x,y=A[:,4],A[:,5]; print('\n##',b,len(A))
    for u in range(2018,2025):
        k=o&(s==u); print(u,k.sum(),'x',np.percentile(x[k],[0,25,50,75,100]).round(0),'y',np.percentile(y[k],[0,25,50,75,100]).round(0))
    for nE,E,L in(('2018-19 / 2023-24',(2018,2019),(2023,2024)),('2018-20 / 2022-24',(2018,2019,2020),(2022,2023,2024))):
        e=np.where(o&np.isin(s,E))[0]; l=np.where(o&np.isin(s,L))[0]; d=np.hypot(x[e][:,None]-x[l],y[e][:,None]-y[l]); c=(abs(A[e][:,None,1]-A[l][:,1])<.7)&(abs(A[e][:,None,2]-A[l][:,2])<.2)
        from scipy.optimize import linear_sum_assignment as H
        for r in(3,5,10,20,40,80):
            def n(m): i,j=H(-m.astype(float)); return int(m[i,j].sum())
            print(nE,'early',len(e),'late',len(l),f'within {r} px: pairs {n(d<=r)}, conditions alike too {n((d<=r)&c)}')
