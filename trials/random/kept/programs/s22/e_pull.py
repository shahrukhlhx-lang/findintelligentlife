# e_pull.py : fetches the G columns of the two row groups and keeps the light curves of the circle in lc.npz
import csv,hashlib,numpy as np,pyarrow.parquet as pq
from e_blocks import *
ids=np.array(sorted(int(r['source_id']) for r in csv.DictReader(open(H/'stars.csv'))),dtype=np.int64); A=[]
for k,n,i in csv.reader(open(H/'parts.csv')):
    t=pq.ParquetFile(HB(k,int(n))).read_row_group(int(i),columns=['source_id','g_n_obs','g_obs_time','g_flux','g_flux_error'],use_threads=False); s=t['source_id'].to_numpy(); m=np.isin(s,ids)
    A.append([t[c].to_numpy()[m] for c in ('source_id','g_n_obs','g_obs_time','g_flux','g_flux_error')]); print(k[-28:],i,m.sum(),'rows',len(set(s[m])),'stars',G.BYTES[0]/1e6,'MB',flush=True)
A=[np.concatenate(q) for q in zip(*A)]; np.savez_compressed(H/'lc.npz',sid=A[0],nobs=A[1],t=A[2],f=A[3],e=A[4]); print('stars asked',len(ids),'with light curve',len(set(A[0])))
with open(H/'blocks.sha256','w') as o: [o.write(hashlib.sha256(f.read_bytes()).hexdigest()+f'  {f.name} {f.stat().st_size}\n') for f in sorted((H/'raw/blocks').iterdir())]
