# f_cut.py : small pictures (24 arcsec) of the 60 picks: colour picture and FITS in g,r,i,z,Y; own round-aperture brightness against neighbours
import csv,io,sys,numpy as np
from net import get,total
P=list(csv.DictReader(open('picks.csv')))
for p in P:
    get('https://www.legacysurvey.org/viewer/cutout.fits',f"cut{p['n']}.fits",release='DECaPS DR2, viewer layer decaps2',params=dict(ra=p['ra'],dec=p['dec'],layer='decaps2',pixscale=.262,size=100,bands='grizY'),bad=lambda b:b[:6]!=b'SIMPLE')
    get('https://www.legacysurvey.org/viewer/cutout.jpg',f"cut{p['n']}.jpg",release='DECaPS DR2, viewer layer decaps2',params=dict(ra=p['ra'],dec=p['dec'],layer='decaps2',pixscale=.262,size=100))
print('MB',total()/1e6)
