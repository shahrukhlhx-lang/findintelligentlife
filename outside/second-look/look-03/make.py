# Unmarked cut-outs of the same place from three plates, for a blind second look. North up, east left.
import numpy as np, sys
from astropy.io import fits
from astropy.wcs import WCS
from astropy.wcs.utils import proj_plane_pixel_scales
from astropy.coordinates import SkyCoord
from scipy.ndimage import map_coordinates
from PIL import Image
D='data/random/s3/stsci_poss2ukstu_%s.gif'; O='outside/second-look/look-03/'
c=SkyCoord(212.0790,-46.4800,unit='deg'); N=900; HALF=150.0   # 5 arcmin wide; the place is not in the middle on purpose
g=np.linspace(HALF,-HALF,N); X,Y=np.meshgrid(g,g)
sky=c.spherical_offsets_by(X*__import__('astropy.units',fromlist=['x']).arcsec,Y*__import__('astropy.units',fromlist=['x']).arcsec)
for n,k in (('A','blue'),('B','ir'),('C','red')):
    h=fits.open(D%k)[0]; w=WCS(h.header); x,y=w.world_to_pixel(sky); im=map_coordinates(h.data.astype(float),[y,x],order=1,mode='nearest')
    print(n,h.header.get('DATE-OBS'),h.header.get('EXPOSURE'),h.header.get('PLATEID'),h.header.get('PLTLABEL'),h.data.shape,proj_plane_pixel_scales(w)*3600)
    lo,hi=np.percentile(im,(2,99.6)); Image.fromarray((255*np.clip((im-lo)/(hi-lo),0,1)**.8).astype('uint8')).save(O+n+'.png')
    if n=='A':
        x0,y0=w.world_to_pixel(c); a=int(x0)-95; b=int(y0)-95; np.savetxt(O+'A-raw.csv',h.data[b:b+190,a:a+190],fmt='%d',delimiter=',')
