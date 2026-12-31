# Gaia DR4 light of star B with its block (public file store): sizes first, G only if BP and RP are too big
import runpy,pathlib,pickle,numpy as np,sys
D=pathlib.Path(__file__).resolve().parent; N=runpy.run_path(str(D/'slow-net.py')); get,H,S=N['get'],N['H'],N['S']; G=runpy.run_path(str(D.parent/'random/follow-up-gaia-store.py')); G['find'].__globals__['get']=get; G['F'].read.__globals__['get']=get
for s in sys.argv[1]:
    (k,n),f,g,C=G['find']('Photometry/EpochPhotometry',int(S[s]['sid'])); R=f.metadata.row_group(g); z={c:R.column(j).total_compressed_size/1e6 for j,c in enumerate(C)}; print(s,k,'group',g,R.num_rows,{c:round(v,2) for c,v in z.items()})
    if len(sys.argv)>2:
        want=('source_id','g_obs_time','g_flux','g_flux_error','bp_flux','rp_flux') if s=='B' else ('source_id','bp_flux','rp_flux') # G of star A is kept already; same rows, same order
        t=f.read_row_group(g,columns=[c for c in C if c in want],use_threads=False); a={c:t[c].to_numpy() for c in t.column_names}
        if s=='B': pickle.dump(a,open(H/'gaia_B.pkl','wb'))
        else: k=a['source_id']==int(S[s]['sid']); pickle.dump({c:v[k] for c,v in a.items()},open(H/'gaia_A.pkl','wb')); print('rows of A',k.sum())
        print(s,'kept',t.num_rows)
