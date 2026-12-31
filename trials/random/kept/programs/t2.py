from gaiabulk import *; import numpy as np, csv
for sh in (1,5):
    ids=np.array(sorted(int(r['source_id']) for r in csv.DictReader(open(f's{sh}/g.csv'))),dtype=np.int64)
    fs={}
    for s in ids[::25]:
        for k in files(int(s)): fs[k]=1
    for k in fs:
        m=pq.ParquetFile(H(*k)).metadata
        for i in range(m.num_row_groups):
            g=m.row_group(i); st=g.column(1).statistics; n=((ids>=st.min)&(ids<=st.max)).sum()
            if n: print(sh,k[0][-28:],i,n,g.num_rows,'g MB',sum(g.column(c).total_compressed_size for c in(1,4,5))/1e6, 'bp rp', sum(g.column(c).total_compressed_size for c in(10,15))/1e6,flush=True)
print(BYTES)
