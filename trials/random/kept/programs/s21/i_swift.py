# i_swift.py : second archive. Which Swift pointings see the glow (131.266,-70.479)? Names of their files at HEASARC.
from fetch import get,H; import numpy as np,re
from astropy.table import Table
from astropy.coordinates import SkyCoord
from astropy.time import Time
t=Table.read(H/'raw/obs_swiftmastr.vot',format='votable'); c=SkyCoord(131.266,-70.479,unit='deg'); s=SkyCoord(t['ra'],t['dec']).separation(c).deg
t['sep']=s; t=t[(s<.2)&(t['xrt_exposure']>50)]; t.sort('sep'); print([x for x in t.colnames])
for r in t:
    print(r['name'],r['orig_obsid'],round(r['sep'],3),r['xrt_exposure'],r['start_time'],[r[k] for k in t.colnames if 'xrt_expo' in k])
    m=Time(float(r['start_time']),format='mjd').strftime('%Y_%m'); b=get(f'https://heasarc.gsfc.nasa.gov/FTP/swift/data/obs/{m}/{r["orig_obsid"]}/xrt/event/',f'raw/dir/swift_{r["orig_obsid"]}.html','Swift archive'); print(re.findall(r'href="(sw[^"]*po_cl[^"]*)".*?(\d+[KM.\d]*)\s*<?',(b or b'').decode()))
