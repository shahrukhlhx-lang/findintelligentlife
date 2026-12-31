import glob,numpy as np,warnings; warnings.filterwarnings('ignore'); from astropy.io import fits; from astropy.wcs import WCS
from scipy.interpolate import RegularGridInterpolator as I2; from scipy.ndimage import map_coordinates
R,D=289.0533,-44.7888; W={}
for b in range(1,7):
    w=fits.open(f's8/full_D{b}.fits')['WCS-WAVE'].data[0]; W[b]=I2((w[1],w[0]),w[2][:,:,0],bounds_error=False,fill_value=None)
fs=sorted(glob.glob('s8/c/*.fits'),key=lambda f:(f[5:7],float(f[8:-5]))); N=117; S=6.2/3600
gx,gy=np.meshgrid(np.arange(N),np.arange(N)); tw=WCS(naxis=2); tw.wcs.ctype=['RA---TAN','DEC--TAN']; tw.wcs.crval=[R,D]; tw.wcs.crpix=[59,59]; tw.wcs.cdelt=[-S,S]; ra,de=tw.wcs_pix2world(gx,gy,0)
O=[];F=[];L=[];T=[];B=[]
for f in fs:
    b=int(f[6]); raw=open(f,'rb').read()+b'\0'*400000
    try:
        import io; h=fits.open(io.BytesIO(raw),ignore_missing_end=True); im=h[1].data.astype(float); hd=h[1].header; fl=h[2].data
    except Exception as e: print(f,e); continue
    x,y=WCS(hd).all_world2pix(ra,de,0)
    o=map_coordinates(im,[y,x],order=1,cval=np.nan); q=map_coordinates((fl&~(1<<21)&~(1<<4)!=0).astype(float),[y,x],order=1,cval=1)
    lam=W[b](np.c_[(y-hd['CRPIX2A']+1).ravel(),(x-hd['CRPIX1A']+1).ravel()]).reshape(N,N)
    O.append(o-np.nanmedian(o)); F.append(q); L.append(lam); T.append(hd['MJD-AVG']); B.append(b)
np.savez('s8/cube.npz',O=np.array(O,dtype='f4'),F=np.array(F,dtype='f4'),L=np.array(L,dtype='f4'),T=T,B=B); print(len(O),'lam',[(b,round(float(np.array(L)[np.array(B)==b].min()),2),round(float(np.array(L)[np.array(B)==b].max()),2)) for b in range(1,7)], 'flagged',np.mean(np.array(F)>0),'mjd',min(T),max(T))
