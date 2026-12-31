# b1_second.py : SUMSS (843 MHz, another telescope) from SkyView, DECaPS2 optical picture with RACS lines, both at the double and at the pale patch
from net import *; import io,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from astropy.io import fits; from astropy.wcs import WCS; from PIL import Image
h=fits.open('raw/racs_mid.fits')[0]; M=h.data*1000.; wm=WCS(h.header); hl=fits.open('raw/racs_low.fits')[0]; Lo=hl.data*1000.; f,a=plt.subplots(2,2,figsize=(18,18))
for (n,r,d),A in zip((('double',133.2720,-55.0884),('patch',133.42187,-55.23751)),a):
    b=get('https://skyview.gsfc.nasa.gov/current/cgi/runquery.pl',dict(Position=f'{r},{d}',Survey='SUMSS 843 MHz',Coordinates='J2000',Return='FITS',Pixels=60,Size=.1667),f'raw/second/{n}_sumss.fits','SUMSS via SkyView','second archive',tries=3,timeout=90)
    try:
        q=fits.open(io.BytesIO(b))[0]; im=q.data*1000.; w=WCS(q.header); X,Y=w.all_world2pix(r,d,0); s=1.4826*np.median(abs(im-np.median(im))); c=im[int(Y)-3:int(Y)+4,int(X)-3:int(X)+4]; print(n,'SUMSS noise %.2f mJy, highest within 30 arcsec %.2f mJy (%.1f noise)'%(s,c.max(),c.max()/s)); A[0].imshow(im,origin='lower',cmap='gray_r',extent=[300,-300,-300,300],vmin=-3*s,vmax=9*s); A[0].plot(0,0,'ro',mfc='none',ms=30)
    except Exception as e: print(n,'SUMSS NOT CHECKED',repr(e)[:80],(b or b'')[:200])
    A[0].set_title(f'{n}: SUMSS 843 MHz'); A[0].set_xlabel('arcsec (east left)')
    b=get('https://www.legacysurvey.org/viewer/cutout.jpg',dict(ra=r,dec=d,layer='decaps2',pixscale=.262,size=300),f'raw/second/{n}_decaps.jpg','DECaPS2','picture'); im=np.asarray(Image.open(io.BytesIO(b))); k=150*.262; A[1].imshow(im,extent=[k,-k,-k,k])
    for D,W,col,s in((M,wm,'cyan',.136),(Lo,WCS(hl.header),'yellow',.209)): x,y=W.all_world2pix(r,d,0); A[1].contour(-(np.arange(D.shape[1])-x)*3,(np.arange(D.shape[0])-y)*3,D,levels=np.array([4,7,11,15])*s,colors=col,linewidths=1)
    A[1].set_xlim(k,-k); A[1].set_ylim(-k,k); A[1].set_title(f'{n}: DECaPS2 optical; lines RACS mid (cyan), low (yellow)'); A[1].set_xlabel('arcsec (east left)')
plt.tight_layout(); plt.savefig('b1_second.png',dpi=50); print('MB',total())
