# f_hipsfits.py : shot 12: MAST gives no FITS cutouts today, so the FITS version at CDS (CDS/P/PanSTARRS/DR1/i, numbers, not JPEG); and another survey (DSS2 red, JPEG) at the same place
import sys; sys.path[:0]=['../s11']; from hips import *; from astropy.io import fits; import numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from scipy import ndimage as nd
R,D=334.1274,64.8894; exec(open('e_fits.py').read().split('def spec')[1].join(['def spec','']).split('fig,ax')[0])
P=[]
for h,n in (('CDS/P/PanSTARRS/DR1/i','ps1_i_cds.fits'),('CDS/P/PanSTARRS/DR1/g','ps1_g_cds.fits')):
    f=get(12,'https://alasky.cds.unistra.fr/hips-image-services/hips2fits',n,dict(hips=h,width=1440,height=1440,projection='TAN',coordsys='icrs',format='fits',ra=R,dec=D,fov=.2),release=h,timeout=200)
    if f: P.append((np.nan_to_num(fits.getdata(f).astype(float)),.5,h+' FITS'))
P.append((np.asarray(Image.open('field_ps1.jpg').convert('RGB'))[720:2160,720:2160,0].astype(float),.5,'colour JPEG tiles, red channel'))
im=field(12,R,D,'CDS/P/DSS2/red','dss_red',1440,.2)
if im: P.append((np.asarray(im)[...,0].astype(float),.5,'DSS2 red JPEG'))
fig,ax=plt.subplots(1,len(P),figsize=(7*len(P),7))
for b,(x,s,t) in zip(ax,P):
    X,f,o=spec(x,s); print(t,o); L=np.log(X+1e-9); b.imshow(L,extent=(f[0],f[-1],f[-1],f[0]),cmap='gray',vmin=np.percentile(L,2),vmax=np.percentile(L,99.95)); b.set(xlabel='waves per arcsec, x',ylabel='waves per arcsec, y',title=t)
plt.tight_layout(); plt.savefig('fourier_fits.png',dpi=50)
