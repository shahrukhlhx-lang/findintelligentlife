# a1_cover.py : which Hubble/Euclid pictures lie within 0.2 degrees? (MAST, IRSA)
from net import *; import json
RA,DE=180.2996,-32.8667
q=dict(service='Mast.Caom.Filtered.Position',format='json',params=dict(columns='obs_collection,instrument_name,obs_id,target_name,s_ra,s_dec,t_min,t_exptime,filters,dataproduct_type,jpegURL,distance',filters=[dict(paramName='obs_collection',values=['HST','HLA','JWST','EUCLID'])],position=f'{RA}, {DE}, 0.2'),pagesize=500,page=1)
b=get('https://mast.stsci.edu/api/v0/invoke',dict(request=json.dumps(q)),'raw/mast_hst.json','MAST today','Hubble/Euclid within 0.2 deg',post=True)
if b:
    d=json.loads(b); print(d.get('status'),len(d.get('data',[]))); [print(x) for x in d.get('data',[])[:40]]
b=get('https://irsa.ipac.caltech.edu/TAP/sync',dict(FORMAT='csv',QUERY=f"SELECT * FROM ivoa.obscore WHERE obs_collection LIKE 'euclid%' AND CONTAINS(POINT('ICRS',s_ra,s_dec),CIRCLE('ICRS',{RA},{DE},0.8))=1"),'raw/irsa_euclid.csv','IRSA today','Euclid pictures near')
print((b or b'')[:1500].decode())
