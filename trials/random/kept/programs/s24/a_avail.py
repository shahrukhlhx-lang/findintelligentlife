# a_avail.py : list of SPHEREx pictures that cover the place (IRSA obscore), no pictures
from fetch import get; import csv,io,collections
R,D=141.9927,-28.0370
b=get('https://irsa.ipac.caltech.edu/TAP/sync','raw/obs.csv','SPHEREx at IRSA today',dict(FORMAT='csv',QUERY=f"SELECT obs_collection,obs_id,energy_bandpassname,t_min,s_ra,s_dec,access_url,access_estsize FROM spherex.obscore WHERE CONTAINS(POINT('ICRS',{R},{D}),s_region)=1"),timeout=200)
r=list(csv.DictReader(io.StringIO(b.decode()))); print(len(r),collections.Counter((x['obs_collection'],x['energy_bandpassname']) for x in r)); print(r[0])
