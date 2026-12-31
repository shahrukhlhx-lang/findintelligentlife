# c2_test.py : two more forms of the FITS cut-out question for pick 1
from net import get
L=[l.split() for l in open('raw/ps1_files_all.txt').read().splitlines()[1:]]; f=[l[7] for l in L if l[2]=='91.89297' and l[4]=='g'][0]; print(f)
for n,q in(('a',dict(ra=91.89297,dec=-15.15153,size=240,format='fits',red=f)),('b',dict(red=f,format='fits',x=91.89297,y=-15.15153,size=240,wcs=1))):
    b=get('https://ps1images.stsci.edu/cgi-bin/fitscut.cgi',f'test_{n}.fits',release='Pan-STARRS DR2 stack',params=q,tries=2,bad=lambda b:b[:6]!=b'SIMPLE'); print(n,len(b) if b else b)
b=get('https://www.legacysurvey.org/viewer/cutout.fits','test_ls.fits',release='Legacy Survey DR10',params=dict(ra=91.89297,dec=-15.15153,layer='ls-dr10',pixscale=.262,size=115,bands='griz'),bad=lambda b:b[:6]!=b'SIMPLE'); 
from astropy.io import fits; import io; d=fits.open(io.BytesIO(b))[0].data; print('LS DR10',d.shape,[(q==0).mean().round(2) for q in d],[q.max() for q in d])
