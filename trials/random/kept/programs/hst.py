import sys,urllib.request,urllib.parse,json
ra,de,r=sys.argv[1:4]
q=dict(service='Mast.Caom.Filtered.Position',format='json',params=dict(columns='obs_collection,instrument_name,obs_id,target_name,s_ra,s_dec,t_min,t_exptime,filters,dataproduct_type,jpegURL,distance',filters=[dict(paramName='obs_collection',values=['HST','HLA','JWST','EUCLID'])],position=f'{ra}, {de}, {r}'),pagesize=500,page=1)
d=json.load(urllib.request.urlopen('https://mast.stsci.edu/api/v0/invoke',data=urllib.parse.urlencode(dict(request=json.dumps(q))).encode(),timeout=90)); D=d.get('data',[]); print(d.get('status'),d.get('msg','')[:200],len(D))
for x in D[:60]: print(*[x.get(k) for k in('obs_collection','instrument_name','obs_id','target_name','s_ra','s_dec','t_exptime','filters','distance')])
