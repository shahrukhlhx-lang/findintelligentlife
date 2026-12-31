# g_native.py : the dark diamond and the fine wave at the camera's own pixel size (0.262 arcsec), bands g r i z
import io,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from astropy.io import fits
from net import get
U='https://www.legacysurvey.org/viewer/cutout.fits'
def g(n,ra,de,s,b='griz'):
    x=get(U,n,release='Legacy Survey DR10, viewer layer ls-dr10',params=dict(ra=ra,dec=de,layer='ls-dr10',pixscale=.262,size=s,bands=b),bad=lambda b:b[:6]!=b'SIMPLE'); h=fits.open(io.BytesIO(x))[0]; print(n,h.data.shape,h.header.get('BANDS'),len(x)); return h.data.astype(float),h.header
if __name__=='__main__':
    d,h=g('diamond.fits',314.1206,-37.3454,190); B=h.get('BANDS','griz'); fig,A=plt.subplots(1,len(d),figsize=(5*len(d),5.3))
    for a,q,b in zip(A,d,B):
        c=q[95-25:95+25,95-25:95+25]; m=np.median(q); s=1.48*np.median(abs(q-m)); a.imshow(q,origin='lower',cmap='gray',vmin=m-4*s,vmax=m+8*s,extent=[24.9,-24.9,-24.9,24.9]); a.set_title(f'{b}: exact zeros {int((q==0).sum())} pixels'); a.set_xlabel('east (arcsec)'); print(b,'zeros',(q==0).sum())
    fig.suptitle('Shot 29: dark diamond at 314.1206 -37.3454, single colours'); fig.tight_layout(); fig.savefig('diamond.png',dpi=65)
