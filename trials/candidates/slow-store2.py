# where A and B stand among the stars of their block: activity index; neighbours in the DR4 environment table within 10 arcsec
import runpy,pathlib,pickle,numpy as np
D=pathlib.Path(__file__).resolve().parent; N=runpy.run_path(str(D/'slow-net.py')); H,S=N['H'],N['S']
for s,v in S.items():
    d=pickle.load(open(H/f'store_ApEmission_{s}.pkl','rb')); a,e=np.array(d['activityindex'],float),np.array(d['activityindex_uncertainty'],float); i=np.flatnonzero(d['source_id']==int(v['sid']))[0]; k=np.isfinite(a)&(e<.004)&(e>0); print(s,'activity index',a[i].round(4),'+-',e[i].round(4),'stars with error below 0.004:',k.sum(),'as high',(a[k]>=a[i]).sum(),'middle',np.median(a[k]).round(4),'99%',np.quantile(a[k],.99).round(4))
    d=pickle.load(open(H/f'store_GaiaSourceEnvironment_{s}.pkl','rb')); r=np.hypot((np.array(d['ra'],float)-v['ra'])*np.cos(np.radians(v['de'])),np.array(d['dec'],float)-v['de'])*3600; j=np.flatnonzero((r<15)|(d['parent_source_id']==int(v['sid']))); print('   environment table: within 15 arcsec or child of the star',[(r[x].round(2),float(d['phot_g_mean_mag'][x]),float(d['distance_to_parent_source'][x])) for x in j],'nearest child of any star in the block',np.nanmin(np.array(d['distance_to_parent_source'],float)))
    p=H/f'store_AllSourceAstrometry_{s}.pkl'
    if p.exists():
        d=pickle.load(open(p,'rb')); i=np.flatnonzero(d['source_id']==int(v['sid']))[0]; w=np.array(d['parallax_error'],float); k=abs(w-w[i])<.35*w[i]; k[i]=False; print('   like stars by parallax error (brightness not loaded)',k.sum()); 
        for c in('ipd_frac_multi_peak','ipd_gof_harmonic_amplitude','ruwe'): z=np.array(d[c],float)[k]; print('    ',c,float(d[c][i]),'share as high',(z>=float(d[c][i])).mean().round(4),'middle',np.nanmedian(z).round(3))
