import numpy as np; from astropy.io import fits; from astropy.wcs import WCS; from PIL import Image; from scipy.ndimage import map_coordinates
import warnings; warnings.filterwarnings('ignore')
w=WCS(naxis=2); N=3600; w.wcs.crpix=[N/2,N/2]; w.wcs.cdelt=[-1/3600,1/3600]; w.wcs.crval=[211.9296,-46.6585]; w.wcs.ctype=['RA---TAN','DEC--TAN']
yy,xx=np.mgrid[0:N,0:N]; sky=w.all_pix2world(np.c_[xx.ravel(),yy.ravel()],0); C=[]
for b in('red','blue','ir'):
    h=fits.open(f's3/stsci_poss2ukstu_{b}.gif')[0]; print(b,h.header.get('DATE-OBS'),h.header.get('PLATEID'),h.header.get('REGION'),h.header.get('EXPOSURE'),h.data.shape)
    p=WCS(h.header).all_world2pix(sky,0); d=map_coordinates(h.data.astype('f4'),[p[:,1].reshape(N,N),p[:,0].reshape(N,N)],order=1,mode='nearest')
    m=np.median(d); s=1.48*np.median(abs(d-m)); C.append(np.clip(np.arcsinh((d-m+2*s)/(3*s))/np.arcsinh(60),0,1))
A=np.array(C,dtype='f2'); np.save('s3/a.npy',A)
rgb=(np.stack([A[2],A[0],A[1]],-1)[::-1].astype('f4')*255).astype('u1'); I=Image.fromarray(rgb); I.save('s3/rgb.png'); I.resize((1400,1400),3).save('s3/all.jpg')
for j in range(3):
    for i in range(3): I.crop((i*1200,j*1200,i*1200+1200,j*1200+1200)).save(f's3/t{j}{i}.jpg',quality=88)
