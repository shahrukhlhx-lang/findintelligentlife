# Gaia DR4 light curves in G, BP and RP: our star and the stars of the same block (public file store, no account); then all Gaia DR4 tables about the star
import runpy,pathlib,pickle,csv,io,numpy as np
D=pathlib.Path(__file__).parent; N=runpy.run_path(str(D/'pair-net.py')); get,tap,ESA,H,SID,ROOT=[N[k] for k in('get','tap','ESA','H','SID','ROOT')]
G=runpy.run_path(str(D.parent/'random/follow-up-gaia-store.py')); G['find'].__globals__['get']=get; G['F'].read.__globals__['get']=get
o=H/'gaia_epoch.pkl'
if not o.exists():
    r=G['find']('Photometry/EpochPhotometry',int(SID)); (k,n),f,g,C=r; R=f.metadata.row_group(g); print(k,'group',g,R.num_rows); z={c:R.column(j).total_compressed_size/1e6 for j,c in enumerate(C)}; print({c:round(v,2) for c,v in z.items()})
    use=[c for c in C if c in('source_id','g_obs_time','g_flux','g_flux_error','bp_obs_time','bp_flux','bp_flux_error','rp_obs_time','rp_flux','rp_flux_error')]; print(use,sum(z[c] for c in use),'MB')
    if sum(z[c] for c in use)<60:
        t=f.read_row_group(g,columns=use,use_threads=False); pickle.dump({c:t[c].to_numpy() for c in use},open(o,'wb')); print('kept',t.num_rows)
