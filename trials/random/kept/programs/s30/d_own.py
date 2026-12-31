# d_own.py : own aperture brightness (radius 1.5 arcsec) in the stack FITS of the 30 extremes against the neighbours in the same cut-out; band pictures; pieces and randoms with axes
import csv,io,warnings,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from PIL import Image
from astropy.io import fits
from astropy.wcs import WCS
warnings.filterwarnings('ignore'); RA,DE=91.7855,-15.1970; cd=np.cos(np.radians(DE))
P=list(csv.DictReader(open('picks.csv'))); K=list(csv.DictReader(open('raw/ps1_mean.csv'))); kr=np.array([float(k['raMean']) for k in K]); kd=np.array([float(k['decMean']) for k in K]); km=np.array([[float(k[b+'MeanPSFMag']) for b in'grizy'] for k in K]); km[km<0]=np.nan
def lin(h):  # Pan-STARRS stacks are stored on an asinh scale (BSOFTEN, BOFFSET)
    d=h.data.astype(float); q=h.header
    if 'BSOFTEN' in q: x=d*.4*np.log(10); d=q['BOFFSET']+q['BSOFTEN']*2*np.sinh(x)
    return d/q.get('EXPTIME',1)
def ap(a,x,y,r=6):
    yy,xx=np.mgrid[:a.shape[0],:a.shape[1]]; d=np.hypot(xx-x,yy-y); g=(d>16)&(d<32); bg=np.nanmedian(a[g]); s=np.nansum((a-bg)[d<=r]); e=1.48*np.nanmedian(abs(a[g]-bg))*np.sqrt((d<=r).sum()); return (25-2.5*np.log10(s),1.0857*e/s) if s>0 else (np.nan,np.nan)
W=csv.writer(open('own.csv','w')); W.writerow('n kind band catalogue own own_error neighbours neighbour_scatter'.split()); pages=[plt.subplots(10,6,figsize=(13,21)) for _ in range(3)]; print('n: own colours g-r r-i i-z z-y | catalogue')
for p in P[:30]:
    n=int(p['n']); a=pages[(n-1)//10][1][(n-1)%10]; o={}
    try: a[0].imshow(Image.open(f'raw/p{n}.jpg'),extent=[15,-15,-15,15])
    except Exception: pass
    a[0].set_title(f"{n} {p['kind']} {p['ra']} {p['dec']}",fontsize=6)
    for j,b in enumerate('grizy'):
        try: h=fits.open(f'raw/p{n}_{b}.fits')[0]
        except Exception: continue
        d=lin(h); w=WCS(h.header).celestial; x0,y0=w.all_world2pix(float(p['ra']),float(p['dec']),0); x,y=w.all_world2pix(kr,kd,0); k=np.where((x>20)&(x<d.shape[1]-20)&(y>20)&(y<d.shape[0]-20)&(np.hypot(x-x0,y-y0)>8)&(km[:,1]<20)&(km[:,j]>13.5))[0]
        v=np.array([ap(d,x[i],y[i])[0]-km[i,j] for i in k]); v=v[np.isfinite(v)]; z=np.median(v) if len(v) else np.nan; s=1.48*np.median(abs(v-z)) if len(v) else np.nan; m,e=ap(d,float(x0),float(y0)); o[b]=m-z; W.writerow([n,p['kind'],b,p[b],round(m-z,3),round(e,3),len(v),round(s,3)])
        X,Y=int(x0),int(y0); q=d[max(0,Y-30):Y+31,max(0,X-30):X+31]; md=np.nanmedian(q); sg=1.48*np.nanmedian(abs(q-md)); a[j+1].imshow(np.arcsinh((q-md)/sg/2),origin='lower',cmap='gray_r',extent=[7.6,-7.6,-7.6,7.6],vmin=-1,vmax=5); a[j+1].set_title(f'{b} cat {p[b]} own {m-z:.2f} ({len(v)})',fontsize=6)
    for q in a: q.tick_params(labelsize=5)
    c=['g','r','i','z','y']; print(n,p['kind'],' '.join('%.2f'%(o.get(u,np.nan)-o.get(t,np.nan)) for u,t in zip(c,c[1:])),'|',' '.join('%.2f'%(float(p[u])-float(p[t])) for u,t in zip(c,c[1:])))
for j,(fig,_) in enumerate(pages,1): fig.suptitle(f'Shot 30: the 30 extremes, page {j}: colour (y,i,g) 30 arcsec, then g r i z y 15 arcsec (asinh grey), offsets in arcsec; mean catalogue and own brightness (number of neighbours)',fontsize=9); fig.tight_layout(rect=(0,0,1,.985)); fig.savefig(f'extremes{j}.png',dpi=70); plt.close(fig)
fig,A=plt.subplots(5,6,figsize=(15,13))
for a,p in zip(A.ravel(),P[30:]):
    try: a.imshow(Image.open(f"raw/p{p['n']}.jpg"),extent=[15,-15,-15,15])
    except Exception: pass
    a.set_title(f"{p['n']} random r={p['r']} g-i={p['g-i']}",fontsize=7); a.tick_params(labelsize=5)
fig.suptitle('Shot 30: 30 random objects (seed 30), 30 arcsec, offsets in arcsec'); fig.tight_layout(); fig.savefig('randoms.png',dpi=65); plt.close()
for k in range(9):
    try: im=Image.open(f'raw/piece{k+1}.jpg')
    except Exception: print('piece',k+1,'missing'); continue
    e0,n0=-(k%3-1)*480.2,(1-k//3)*480.2; fig,a=plt.subplots(figsize=(13,13.3)); a.imshow(im,extent=[e0+240,e0-240,n0-240,n0+240]); t=np.linspace(0,7,300); a.plot(720*np.cos(t),720*np.sin(t),'c',lw=.6); a.set_xlim(e0+240,e0-240); a.set_ylim(n0-240,n0+240); a.set_title(f'Shot 30 piece {k+1}: Pan-STARRS stack y,i,g, offsets from {RA} {DE}'); a.set_xlabel('east (arcsec)'); a.set_ylabel('north (arcsec)'); fig.tight_layout(); fig.savefig(f'field{k+1}.png',dpi=65); plt.close()
