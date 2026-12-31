# b_avail.py : reads the observation lists of a_avail.py; prints the nearest pointings.
import pathlib,numpy as np
from astropy.table import Table
from astropy.coordinates import SkyCoord
import astropy.units as u
H=pathlib.Path(__file__).parent/'raw'; c=SkyCoord(131.0582,-70.4024,unit='deg')
t=Table.read(H/'tables.vot',format='votable'); print([str(x) for x in t['table_name'] if 'eros' in str(x) or 'eras' in str(x)])
for n in ('xmmmaster','chanmaster','swiftmastr','rosmaster'):
    t=Table.read(H/f'obs_{n}.vot',format='votable'); print(n,len(t))
    if len(t):
        s=SkyCoord(t['ra'],t['dec']).separation(c).deg; print(' nearest deg',np.sort(s)[:8].round(3)); print(' names',sorted(set(map(str,t['name'])))[:20]); k=[x for x in t.colnames if 'expos' in x]; print(k); print(t[k][np.argsort(s)[:8]])
