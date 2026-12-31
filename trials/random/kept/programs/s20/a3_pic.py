# a3_pic.py : RACS pictures of the whole circle (0.44 deg, 3 arcsec pixels, FITS) from the picture servers in Strasbourg (two names) or SkyView
from net import *; import io,numpy as np; from astropy.io import fits
RA,DE=133.2220,-55.1530
for lab,h in(('low','CSIRO/P/RACS/low/I'),('mid','CSIRO/P/RACS/mid/I'),('high','CSIRO/P/RACS/high/I')):
    for s in('alasky.cds.unistra.fr','alaskybis.cds.unistra.fr'):
        b=get(f'https://{s}/hips-image-services/hips2fits',dict(hips=h,width=528,height=528,projection='TAN',coordsys='icrs',format='fits',ra=RA,dec=DE,fov=.44),f'raw/racs_{lab}.fits',h+' via '+s,'picture',tries=2,timeout=90)
        if b: d=fits.open(io.BytesIO(b))[0].data; print(lab,s,d.shape,'spread',np.nanstd(d),'filled %.2f'%np.isfinite(d).mean()); break
