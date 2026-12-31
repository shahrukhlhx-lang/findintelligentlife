# d_pics.py : pictures with axes: sources (rows) x epochs (columns); 30 random empty places (seed 26); whole field per epoch. Writes random_places.csv
import glob,re,csv,warnings,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import map_coordinates,uniform_filter
warnings.filterwarnings('ignore')
RA,DE,R=313.9901,10.1302,.2; cd=np.cos(np.radians(DE)); T=[]
for f in sorted(glob.glob('raw/ql_*.fits')):
    h=fits.open(f); T.append((int(re.search(r'VLASS(\d)',f)[1]),np.squeeze(h[0].data).astype(float),WCS(h[0].header).celestial,h[0].header['DATE-OBS'][:10]))
def stamp(ra,de,ep,half,px):
    n=int(2*half/px)+1; o=np.linspace(-half,half,n); X,Y=np.meshgrid(o,o); r=ra+X/3600/cd; d=de+Y/3600; out=np.full(X.shape,np.nan); w=np.full(X.shape,-1.); dt=''
    for e,a,W,t in T:
        if e!=ep: continue
        x,y=W.all_world2pix(r,d,0); b=np.minimum(np.minimum(x,y),np.minimum(a.shape[1]-1-x,a.shape[0]-1-y)); ok=b>1
        v=map_coordinates(np.nan_to_num(a),[y,x],order=1,cval=np.nan); u=ok&(b>w); out[u]=v[u]; w[u]=b[u]; dt=t
    return out*1e3,dt   # x axis: east offset positive to the right in the array; plotted inverted
def panel(ax,ra,de,ep,half,px,title,mark=True,vm=None):
    s,dt=stamp(ra,de,ep,half,px); im=ax.imshow(s,origin='lower',extent=[-half,half,-half,half],cmap='gray_r',vmin=-.4,vmax=vm or max(1.0,np.nanmax(s)*.6),interpolation='nearest'); ax.invert_xaxis(); ax.set_title(f'{title} {dt} max {np.nanmax(s):.2f}',fontsize=7); ax.tick_params(labelsize=6); return im
if __name__=='__main__':
    S={}
    for r in csv.DictReader(open('sources.csv')): S[r['id']]=(float(r['ra']),float(r['dec']))
    fig,A=plt.subplots(len(S),4,figsize=(12,3*len(S)))
    for a,(i,p) in zip(A,S.items()):
        for ax,e in zip(a,(1,2,3,4)): panel(ax,*p,e,20,.5,f'src {i} VLASS{e}'); ax.axhline(0,lw=.3,color='r'); ax.axvline(0,lw=.3,color='r')
        a[0].set_ylabel('north offset (arcsec)',fontsize=7)
    for ax in A[-1]: ax.set_xlabel('east offset (arcsec)',fontsize=7)
    fig.suptitle('Shot 26: the 7 radio sources in VLASS epochs 1-4 (3 GHz, mJy/beam)'); fig.tight_layout(rect=(0,0,1,.985)); fig.savefig('src.png',dpi=80); plt.close()
    g=np.random.default_rng(26); L=[]
    while len(L)<30:
        x,y=g.uniform(-R,R,2)
        q=(RA+x/cd,DE+y)
        if np.hypot(x,y)<R and all(np.hypot((q[0]-p[0])*cd,q[1]-p[1])*3600>40 for p in S.values()): L.append(q)
    w=csv.writer(open('random_places.csv','w')); w.writerow(['n','ra','dec']); [w.writerow([i,round(a,5),round(b,5)]) for i,(a,b) in enumerate(L,1)]
    fig,A=plt.subplots(15,8,figsize=(16,30))
    for k,p in enumerate(L):
        for e in range(4): ax=A[k//2,(k%2)*4+e]; panel(ax,*p,e+1,20,.5,f'rnd {k+1} V{e+1}',vm=.8)
    fig.suptitle('Shot 26: 30 random empty places (seed 26), VLASS epochs 1-4, 40 arcsec wide, offsets in arcsec, mJy/beam, grey -0.4 to 0.8'); fig.tight_layout(rect=(0,0,1,.985)); fig.savefig('rnd.png',dpi=60); plt.close()
    fig,A=plt.subplots(2,2,figsize=(15,15))
    for ax,e in zip(A.ravel(),(1,2,3,4)):
        s,dt=stamp(RA,DE,e,756,1.0); s=uniform_filter(np.nan_to_num(s),3); ax.imshow(s,origin='lower',extent=[-756,756,-756,756],cmap='gray_r',vmin=-.25,vmax=.5); ax.invert_xaxis(); ax.set_title(f'VLASS{e} {dt}, smoothed 3 arcsec, mJy/beam'); ax.set_xlabel('east (arcsec)'); ax.set_ylabel('north (arcsec)'); t=np.linspace(0,7,200); ax.plot(720*np.cos(t),720*np.sin(t),'r',lw=.4)
        for i,p in S.items(): ax.text((p[0]-RA)*cd*3600,(p[1]-DE)*3600+25,i,color='b')
    fig.suptitle('Shot 26: whole field, circle 0.2 deg'); fig.tight_layout(); fig.savefig('field.png',dpi=80)
