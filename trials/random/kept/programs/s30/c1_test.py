# c1_test.py : why do the FITS cut-outs fail? jpg of one colour; FITS of the warp name; plain file address (HEAD only)
from net import get
import urllib.request
f='/rings.v3.skycell/0988/010/rings.v3.skycell.0988.010.stk.r.unconv.fits'
b=get('https://ps1images.stsci.edu/cgi-bin/fitscut.cgi','test_r.jpg',release='Pan-STARRS DR2 stack',params=dict(ra=91.89297,dec=-15.15153,size=240,format='jpg',red=f)); print('one-colour jpg',len(b) if b else b)
