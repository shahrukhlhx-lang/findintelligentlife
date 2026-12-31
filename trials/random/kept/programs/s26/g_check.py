# g_check.py : RACS catalogues and NVSS in the circle (second archive), SkyDex list
import json
from net import get
def show(n,b,k=40): print('==',n); print('\n'.join(b.decode('utf8','replace').splitlines()[:k]) if b else ('NONE FOUND (empty answer)' if b is not None else 'NOT CHECKED'))
for t in ('racs_low2_v02','racs_mid_sources_v01','racs_high_sources_v01'):
    c=get('https://casda.csiro.au/casda_vo_tools/tap/sync',f'cols_{t}.csv',release='CASDA',params=dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',QUERY=f"SELECT column_name FROM TAP_SCHEMA.columns WHERE table_name='AS110.{t}'"))
    C=[x.strip('"') for x in (c or b'').decode().split()]; print(t,C[:60])
    pick=[x for x in C if x in('source_name','name','ra','dec','ra_deg_cont','dec_deg_cont','e_ra','e_dec','total_flux_source','e_total_flux_source','total_flux','e_total_flux','peak_flux','e_peak_flux','flux_peak','flux_int','scan_start_mjd','obs_start_utc')]
    r=[x for x in C if x in('ra','ra_deg_cont')]; d=[x for x in C if x in('dec','dec_deg_cont')]
    if not r: continue
    show(t,get('https://casda.csiro.au/casda_vo_tools/tap/sync',f'{t}.csv',release='CASDA '+t,params=dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',QUERY=f"SELECT {','.join(pick)} FROM AS110.{t} WHERE {d[0]} BETWEEN 9.92 AND 10.34 AND {r[0]} BETWEEN 313.777 AND 314.203")))
show('NVSS (HEASARC)',get('https://heasarc.gsfc.nasa.gov/xamin/vo/tap/sync','nvss2.txt',release='NVSS at HEASARC',params=dict(REQUEST='doQuery',LANG='ADQL',QUERY="SELECT name,ra,dec,flux_20_cm,flux_20_cm_error FROM nvss WHERE CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',313.9901,10.1302,0.21))=1")),80)
