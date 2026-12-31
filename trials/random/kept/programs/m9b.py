from gaiabulk import *; import csv,sys
I=sorted(int(r['source_id']) for r in csv.DictReader(open('s9/g.csv'))); C=[int(x) for x in open('s9/ids').read().split()][:12]
K=files(I[0]); print(len(K),'files'); lo,hi=0,len(K)-1
def rng(j):
    f=pq.ParquetFile(H(*K[j])); m=f.metadata; n=[m.row_group(0).column(i).path_in_schema for i in range(m.num_columns)]; return m,n,[(m.row_group(g).column(n.index('source_id')).statistics.min,m.row_group(g).column(n.index('source_id')).statistics.max) for g in range(m.num_row_groups)]
while lo<hi:
    j=(lo+hi)//2; m,n,r=rng(j)
    if r[-1][1]<I[0]: lo=j+1
    else: hi=j
for j in range(lo,min(lo+3,len(K))):
    m,n,r=rng(j)
    for g,(a,b) in enumerate(r):
        w=[c for c in I if a<=c<=b]
        if w: q=m.row_group(g); print(j,K[j],g,len(w),'cands',[C.index(c) for c in C if a<=c<=b],{x:round(q.column(i).total_compressed_size/1e6,1) for i,x in enumerate(n) if x in('source_id','g_obs_time','g_flux','bp_flux','bp_flux_error','rp_flux','bp_mag','rp_mag')},q.column(1).has_offset_index)
print(BYTES)
