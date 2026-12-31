# The short line on plate I7793 of 1982 in two scans of the same glass: DSS (STScI) and SuperCOSMOS (Edinburgh)
import warnings; warnings.filterwarnings('ignore')
import numpy as np, sys
from astropy.io import fits; from astropy.wcs import WCS; from astropy.coordinates import SkyCoord; import astropy.units as u
from PIL import Image; from scipy.ndimage import map_coordinates
m=SkyCoord(212.07880,-46.44482,unit='deg'); g=np.linspace(40,-40,500); X,Y=np.meshgrid(g,g); sky=m.spherical_offsets_by(X*u.arcsec,Y*u.arcsec); W=Image.new('L',(1500,500))
for i,f in enumerate(('data/random/s3/stsci_poss2ukstu_ir.gif','data/second-look/I.fits.gz','data/second-look/R.fits.gz')):
    h=fits.open(f)[0]; H=h.header; print({k:H.get(k) for k in ('CTYPE1','CRPIX1','CRPIX2','CRVAL1','CRVAL2','CDELT1','CDELT2','CD1_1','XPIXELSZ','PLATENUM','DATE-OBS')})
    if i:
        for k in list(H):
            if k.startswith(('AMD','PPO','PLT','OBJCT','CNPIX','XPIX','YPIX')): del H[k]
    x,y=WCS(H).world_to_pixel(sky); im=map_coordinates(h.data.astype(float),[y,x],order=0,mode='nearest'); lo,hi=np.percentile(im,(2,99.5)); W.paste(Image.fromarray((255*np.clip((im-lo)/(hi-lo),0,1)).astype('uint8')),(i*500,0))
W.save(sys.argv[1])
