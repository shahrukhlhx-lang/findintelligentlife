# e_fits.py : shot 12: the original Pan-STARRS FITS numbers (i, stack), 1400 x 1400 points of 0.25 arcsec: is the grid in them, or only in the coloured JPEG pictures?
import sys; sys.path[:0]=['../s11']; import ps1tiles; from lib import *; from astropy.io import fits; import numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from scipy import ndimage as nd
r,d,F=ps1tiles.names('12',334.1274,64.8894,0,1); f=get(12,'https://ps1images.stsci.edu/cgi-bin/fitscut.cgi','ps1_i_01.fits',dict(red=F['i'],format='fits',x='%.5f'%r,y='%.5f'%d,size=1400,wcs=1),release='Pan-STARRS DR1 stack, i',timeout=200)
h=fits.open(f)[0]; print({k:h.header[k] for k in h.header if k[:3] in('CRV','CDE','CD1','CD2','PC0','NAX')}); a=np.nan_to_num(h.data.astype(float)); j=np.asarray(ps1tiles.Image.open('ps1_yig_01.jpg').convert('RGB'))[...,1].astype(float)
def spec(a,S0):
    n=a.shape[0]; g=np.clip(a,np.percentile(a,1),np.percentile(a,97)); g-=g.mean(); w=np.hanning(n); X=np.fft.fftshift(abs(np.fft.fft2(g*w[:,None]*w[None]))**2); f=np.arange(-n//2,n//2)/(n*S0); U,V=np.meshgrid(f,f); q=np.hypot(U,V); S=nd.uniform_filter(X,3)/nd.uniform_filter(X,41); S[(q<.15)|(U<0)|(q>.95)]=0; o=[]
    for i in np.argsort(-S.ravel())[:400]:
        c=(U.ravel()[i],V.ravel()[i])
        if all(np.hypot(c[0]-k[0],c[1]-k[1])>.02 for k in o): o.append((*c,1/np.hypot(*c),S.ravel()[i]))
        if len(o)>=6: break
    return X,f,[tuple(round(float(v),3) for v in z) for z in o]
fig,ax=plt.subplots(1,2,figsize=(16,8))
for b,(x,s,t) in zip(ax,((a,.25,'original FITS numbers'),(j,.5,'JPEG picture of the same place'))):
    X,f,o=spec(x,s); print(t,o); L=np.log(X+1e-9); b.imshow(L,extent=(f[0],f[-1],f[-1],f[0]),cmap='gray',vmin=np.percentile(L,2),vmax=np.percentile(L,99.95)); b.set(xlim=(-1,1),ylim=(-1,1),xlabel='waves per arcsec, x',ylabel='waves per arcsec, y',title=f'Shot 12, Pan-STARRS i: Fourier picture, {t}')
plt.tight_layout(); plt.savefig('fourier_fits.png',dpi=65)
