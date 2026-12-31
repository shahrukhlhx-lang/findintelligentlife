# e_events.py : fetches the event list (untouched) and keeps the photons of the field as field.npz
from fetch import get,H; import numpy as np, hashlib
from astropy.io import fits
U='https://heasarc.gsfc.nasa.gov/FTP/srg/data/erosita/erass1/obs/159/129/EXP_010/em01_129159_020_EventList_c010.fits.gz'
f='raw/em01_129159_020_EventList_c010.fits.gz'; b=get(U,f,'eROSITA-DE DR1 (c010)',timeout=600,maxmb=70); print(len(b),hashlib.sha256(b).hexdigest())
h=fits.open(H/f); h.info(); e=h[1].data; print(h[1].columns.names); print({k:h[1].header.get(k) for k in ('MJDREF','MJDREFI','MJDREFF','TIMESYS','DATE-OBS','DATE-END','RA_OBJ','DEC_OBJ')})
R,D=131.0582,-70.4024; x=(e['RA']-R)*np.cos(np.radians(e['DEC']))*3600; y=(e['DEC']-D)*3600; k=np.hypot(x,y)<830
o={c:np.array(e[c][k]) for c in ('RA','DEC','TIME','PI','TM_NR','FLAG','PHI','THETA','PAT_TYP') if c in h[1].columns.names}; np.savez(H/'field.npz',**o); print(k.sum(),'photons'); 
g=[x.name for x in h if 'GTI' in x.name]; print(g)
