# g_own.py : own aperture brightness (radius 1.05 arcsec) of the picks in the FITS cut-outs, corrected with the neighbours in the same cut-out; band pictures of the 30 extremes, colour pictures of the 30 random
import csv,io,numpy as np,warnings,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from PIL import Image
from astropy.io import fits
from astropy.wcs import WCS
warnings.filterwarnings('ignore')
P=list(csv.DictReader(open('picks.csv'))); K=list(csv.DictReader(open('raw/decaps_box.csv'))); kr=np.array([float(k['ra']) for k in K]); kd=np.array([float(k['dec']) for k in K]); km=np.array([[float(k['mean_mag_'+b] or 'nan') for b in'grizy'] for k in K])
def ap(a,x,y,r=4):
    yy,xx=np.mgrid[0:a.shape[0],0:a.shape[1]]; d=np.hypot(xx-x,yy-y); bg=np.nanmedian(a[(d>9)&(d<18)]); s=np.nansum((a-bg)[d<=r]); return 22.5-2.5*np.log10(s) if s>0 else np.nan
W=csv.writer(open('own.csv','w')); W.writerow('n kind g_own r_own i_own z_own Y_own own_minus_catalogue(g r i z Y) neighbours scatter peak_flux_g..Y nan_pixels'.split(' '))
pages=[plt.subplots(10,6,figsize=(13,21)) for _ in range(3)]
for p in P:
    n=int(p['n']); 
    try: h=fits.open(f'raw/cut{n}.fits')[0]
    except Exception as e: W.writerow([n,p['kind'],'not available']); continue
    w=WCS(h.header).celestial; d=h.data.astype(float); x0,y0=w.all_world2pix(float(p['ra']),float(p['dec']),0)
    x,y=w.all_world2pix(kr,kd,0); k=(x>14)&(x<86)&(y>14)&(y<86)&(np.hypot(x-x0,y-y0)>3)&(km[:,1]<19.5); k=np.where(k)[0]
    if len(k)<2: k=np.where((x>14)&(x<86)&(y>14)&(y<86)&(np.hypot(x-x0,y-y0)>3))[0]   # too few bright neighbours: take all up to r=20
    df=np.array([[ap(d[b],x[i],y[i])-km[i,b] for b in range(5)] for i in k]) if len(k) else np.full((1,5),np.nan); c=np.nanmedian(df,0); s=1.4826*np.nanmedian(abs(df-c),0); own=np.array([ap(d[b],float(x0),float(y0)) for b in range(5)])-c; cat=np.array([float(p[b]) if p[b] else np.nan for b in'grizY'])
    X,Y=int(round(float(x0))),int(round(float(y0))); W.writerow([n,p['kind']]+list(own.round(2))+[' '.join('%+.2f'%q for q in own-cat),len(k),' '.join('%.2f'%q for q in s),' '.join('%.0f'%np.nanmax(d[b][Y-3:Y+4,X-3:X+4]) for b in range(5)),int((d==0).sum())])
    if n<=30:
        a=pages[(n-1)//10][1][(n-1)%10]; a[0].imshow(Image.open(f'raw/cut{n}.jpg'),extent=[13.1,-13.1,-13.1,13.1]); a[0].set_title(f"{n} {p['kind']} {p['ra']} {p['dec']}",fontsize=6)
        for b in range(5):
            q=d[b][20:80,20:80]; m=np.nanmedian(q); a[b+1].imshow(np.arcsinh((q-m)/.5),origin='lower',cmap='gray_r',extent=[7.9,-7.9,-7.9,7.9],vmin=-1,vmax=7); a[b+1].set_title(f"{'grizY'[b]} cat {cat[b]:.2f} own {own[b]:.2f}",fontsize=6)
        for q in a: q.tick_params(labelsize=5)
for j,(fig,_) in enumerate(pages,1): fig.suptitle(f'Shot 28: the 30 extremes, page {j}: colour 26 arcsec, then g r i z Y 16 arcsec (arcsinh grey), offsets in arcsec, east left',y=.998); fig.tight_layout(rect=(0,0,1,.985)); fig.savefig(f'extremes{j}.png',dpi=70); plt.close(fig)
fig,A=plt.subplots(5,6,figsize=(15,13))
for a,p in zip(A.ravel(),P[30:]):
    try: a.imshow(Image.open(f"raw/cut{p['n']}.jpg"),extent=[13.1,-13.1,-13.1,13.1]); a.plot([2,4],[0,0],'y',lw=.7)
    except Exception: pass
    a.set_title(f"{p['n']} random r={p['r']} g-i={p['g-i']}",fontsize=7); a.tick_params(labelsize=5)
fig.suptitle('Shot 28: 30 random stars (seed 28), colour pictures, offsets in arcsec'); fig.tight_layout(); fig.savefig('randoms.png',dpi=65)
