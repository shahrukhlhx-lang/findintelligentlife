# g_lc.py <sources.csv> out.npz [minimum of our stars in a row group] : G light curves (time, flux, error) of our sources from the public DR4 store
from g_bulk import *
I=ids(sys.argv[1]); mn=int(sys.argv[3]) if len(sys.argv)>3 else 1; A=[]
for k,n,g,a,b,nr,z in groups('EpochPhotometry',I):
    c=int(((I>=a)&(I<=b)).sum())
    if c<mn: print('left out',k,g,'holds',c,'of our sources'); continue
    t=pq.ParquetFile(H(BASE['EpochPhotometry']+k,n)).read_row_group(g,columns=['source_id','g_obs_time','g_flux','g_flux_error'],use_threads=False)
    s=t['source_id'].to_numpy(); m=np.isin(s,I); A.append([s[m]]+[t[q].to_numpy(zero_copy_only=False)[m].astype(float) for q in('g_obs_time','g_flux','g_flux_error')]); print(k,g,int(m.sum()),'measurements')
np.savez_compressed(HERE/sys.argv[2],**{q:np.concatenate([x[j] for x in A]) for j,q in enumerate(('sid','t','f','e'))})
