from gaiabulk import *; import numpy as np,csv
ids=np.array(sorted(int(r['source_id']) for r in csv.DictReader(open('s9/g.csv')))); K=files(int(ids[0]))[5]
c=['source_id','g_obs_time','g_flux','bp_flux','bp_flux_error','rp_flux']; t=pq.ParquetFile(H(*K)).read_row_group(1,columns=c,use_threads=False)
s=t['source_id'].to_numpy(); m=np.isin(s,ids); np.savez_compressed('s9/lc.npz',**{k:t[k].to_numpy()[m] for k in c}); print(m.sum(),len(set(s[m])),BYTES)
