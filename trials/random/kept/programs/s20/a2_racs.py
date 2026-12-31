# a2_racs.py (from shot 18, new place) : all RACS sources (three frequencies, two dates at the low one) in the circle, from CASDA; column names asked first
from net import *; import csv,io
RA,DE=133.2220,-55.1530; U='https://casda.csiro.au/casda_vo_tools/tap/sync'
T=['AS110.racs_dr1_sources_galacticregion_v2021_08_v02','AS110.racs_dr1_sources_galacticcut_v2021_08_v02','AS110.racs_low2_v02','AS110.racs_dr1_gaussians_galacticcut_v2021_08_v02','AS110.racs_mid_components_v01','AS110.racs_high_components_v01','AS110.racs_mid_25arcsec_sources_v01','AS110.racs_mid_sources_v01','AS110.racs_high_sources_v01']
for t in T:
    b=get(U,dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',QUERY=f"SELECT column_name FROM TAP_SCHEMA.columns WHERE table_name='{t}'"),f'raw/col_{t[6:]}.csv','CASDA today','columns'); c=(b or b'').decode().split()[1:]
    r,d=next((x for x in c if x in('ra','ra_deg_cont')),'ra'),next((x for x in c if x in('dec','dec_deg_cont')),'dec')
    b=get(U,dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',QUERY=f"SELECT * FROM {t} WHERE 1=CONTAINS(POINT('ICRS',{r},{d}),CIRCLE('ICRS',{RA},{DE},0.2))"),f'raw/{t[6:]}.csv',t,'sources in the circle',timeout=150)
    print(t,r,d,'rows',(b or b'\n').count(b'\n')-1,c[:60])
