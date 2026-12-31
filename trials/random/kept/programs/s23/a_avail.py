# a_avail.py : which Hubble, Webb and Euclid pictures exist at the place of shot 23? (MAST list and IRSA observation list; no pictures)
from fetch import get; import json
R,D=285.9258,-12.3291
q=dict(service='Mast.Caom.Filtered.Position',format='json',params=dict(columns='obs_collection,instrument_name,obs_id,target_name,s_ra,s_dec,t_min,t_exptime,filters,dataproduct_type,jpegURL,distance',filters=[dict(paramName='obs_collection',values=['HST','HLA','JWST','EUCLID'])],position=f'{R}, {D}, 0.5'),pagesize=500,page=1)
b=get('https://mast.stsci.edu/api/v0/invoke','raw/mast.json','MAST today',dict(request=json.dumps(q)),post=True)
if b:
    d=json.loads(b); X=d.get('data',[]); print(d.get('status'),d.get('msg','')[:200],len(X)); [print(*[x.get(k) for k in('obs_collection','instrument_name','obs_id','target_name','s_ra','s_dec','t_exptime','filters','distance')]) for x in sorted(X,key=lambda x:x.get('distance') or 0)[:30]]
b=get('https://irsa.ipac.caltech.edu/TAP/sync','raw/irsa_euclid.csv','IRSA ObsCore today',dict(FORMAT='csv',QUERY=f"SELECT obs_collection,instrument_name,energy_bandpassname,s_ra,s_dec,t_min,access_estsize FROM ivoa.obscore WHERE obs_collection LIKE 'euclid%' AND CONTAINS(POINT('ICRS',s_ra,s_dec),CIRCLE('ICRS',{R},{D},0.7))=1"))
if b: print(b.count(b'\n')-1,'Euclid rows'); print(b[:800].decode())
