# pull.py <shot> <file key> <row group>... : keep only field sources, G light curves
from gaiabulk import *; import numpy as np, csv, sys
sh=sys.argv[1]; ids=np.array(sorted(int(r['source_id']) for r in csv.DictReader(open(f's{sh}/g.csv'))),dtype=np.int64)
F={k[0][-28:]:k for l in open(D+'epsizes.txt') for k in [(l.split()[0][2:],int(l.split()[1]))]}
for a in sys.argv[2:]:
    k,g=a.split(':'); f=pq.ParquetFile(H(*F[k])); t=f.read_row_group(int(g),columns=['source_id','g_obs_time','g_flux','g_flux_error'],use_threads=False)
    s=t['source_id'].to_numpy(); m=np.isin(s,ids); q=lambda c:t[c].to_numpy()[m]
    np.savez_compressed(f's{sh}/lc_{k[8:20]}_{g}.npz',sid=s[m],t=q('g_obs_time'),f=q('g_flux'),e=q('g_flux_error'))
    print(a,m.sum(),len(set(s[m])),BYTES,flush=True)
