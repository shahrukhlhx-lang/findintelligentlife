# f_check.py : other archives at the 7 radio sources: RACS (CASDA), NVSS (HEASARC), Gaia DR3 (IRSA copy), Pan-STARRS (MAST), SIMBAD copy at Harvard
import csv
from net import get
S={r['id']:(r['ra'],r['dec']) for r in csv.DictReader(open('sources.csv'))}
def show(n,b,k=12): print('==',n); print('\n'.join(b.decode('utf8','replace').splitlines()[:k]) if b else ('NONE FOUND (empty answer)' if b is not None else 'NOT CHECKED'))
vb=lambda b:b'QUERY_STATUS" value="ERROR' in b or b'<html' in b[:200].lower()
show('RACS tables',get('https://casda.csiro.au/casda_vo_tools/tap/sync','racs_tables.csv',release='CASDA',params=dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',QUERY="SELECT table_name FROM TAP_SCHEMA.tables WHERE table_name LIKE '%racs%'"),bad=vb),60)
show('NVSS',get('https://heasarc.gsfc.nasa.gov/xamin/vo/tap/sync','nvss.csv',release='NVSS at HEASARC',params=dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',QUERY="SELECT name,ra,dec,flux_20_cm,flux_20_cm_error FROM nvss WHERE CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',313.9901,10.1302,0.21))=1"),bad=vb),30)
for i,(r,d) in S.items():
    show(f'PS1 mean, src {i} {r} {d}',get('https://catalogs.mast.stsci.edu/api/v0.1/panstarrs/dr2/mean.csv',f'ps1_{i}.csv',release='Pan-STARRS DR2',params=dict(ra=r,dec=d,radius=2/3600,**{'nDetections.gte':2},columns='[objName,raMean,decMean,nDetections,gMeanKronMag,rMeanKronMag,iMeanKronMag,zMeanKronMag,iMeanPSFMag]')),4)
