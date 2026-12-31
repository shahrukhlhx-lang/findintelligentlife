# b2_second.py : the place of the band in two other surveys (Legacy DR9 jpg 2 arcmin, SDSS DR17 jpg) beside the two ZTF exposures; counts of band exposures before and after May 2019
import io,re,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from PIL import Image; from astropy.io import fits; from net import *
r,d=129.667,34.586; f,a=plt.subplots(1,4,figsize=(22,6))
for ax,k in zip(a,(1,3)): im=fits.open(HERE/f'raw/pic/band_{k}.fits')[0].data.astype(float)[88:208,88:208]; m=np.median(im); ax.imshow(im,cmap='gray_r',origin='lower',extent=[-60,60,-60,60],vmin=m-10,vmax=m+50); ax.set_title(f'ZTF exposure {k}'); ax.set_xlabel('arcsec on the camera')
for ax,(n,u,q) in zip(a[2:],(('Legacy DR9','https://www.legacysurvey.org/viewer/cutout.jpg',dict(ra=r,dec=d,layer='ls-dr9',pixscale=.4,size=300)),('SDSS DR17','https://skyserver.sdss.org/dr17/SkyServerWS/ImgCutout/getjpeg',dict(ra=r,dec=d,scale=.4,width=300,height=300)))):
    b=get(u,q,f'raw/second/band_{n.split()[0]}.jpg',n,'second archive'); ax.set_title(n+': '+('' if b else 'no answer')); ax.set_xlabel('arcsec (east left)')
    if b: ax.imshow(np.asarray(Image.open(io.BytesIO(b))),extent=[60,-60,-60,60])
plt.tight_layout(); plt.savefig('b2_band_second.png',dpi=50)
L=[l for l in open('b1.txt') if ' band ' in l and 'errors' in l]; F=[(l[:10],'field 664' in l,'<==' in l) for l in L]
print('field 664 up to 2019-05-01:',sum(q[1] and q[0]<'2019-05-01' for q in F),'with band',sum(q[2] and q[0]<'2019-05-01' for q in F),'; later:',sum(q[1] and q[0]>='2019-05-01' for q in F),'with band',sum(q[2] and q[0]>='2019-05-01' for q in F),'; other fields all dates:',sum(not q[1] for q in F),'with band',sum(q[2] and not q[1] for q in F))
