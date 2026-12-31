# a_mast.py <shot> <ra> <dec> : which HST/HLA/JWST/Euclid pictures exist within 0.2 deg (MAST)
import sys,json,collections; from lib import *
n,ra,de=sys.argv[1:4]
q=dict(service='Mast.Caom.Filtered.Position',format='json',params=dict(columns='obs_collection,instrument_name,obs_id,target_name,s_ra,s_dec,t_min,t_exptime,filters,dataproduct_type,jpegURL,dataURL,distance',filters=[dict(paramName='obs_collection',values=['HST','HLA','JWST','EUCLID'])],position=f'{ra}, {de}, 0.2'),pagesize=2000,page=1)
f=get(n,'https://mast.stsci.edu/api/v0/invoke','mast.json',dict(request=json.dumps(q)),post=True,release='MAST CAOM, live')
if f:
    d=json.loads(f.read_text()); D=d.get('data',[]); print(d.get('status'),d.get('msg'),len(D))
    print(collections.Counter((x['obs_collection'],x['instrument_name'],x['filters'],x['dataproduct_type'],x['target_name']) for x in D).most_common(60))
