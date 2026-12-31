from gaiabulk import *; import csv
I=sorted(int(r['source_id']) for r in csv.DictReader(open('s9/g.csv'))); C=[int(x) for x in open('s9/ids').read().split()][:12]
F={}
for s in I:
    for k in files(s): F.setdefault(k,[]).append(s)
print({k:len(v) for k,v in F.items()})
for k,v in list(F.items())[:4]:
    f=pq.ParquetFile(H(*k)); m=f.metadata; print(k[0][-28:],m.num_rows,m.num_row_groups,'read',BYTES)
    n=[m.row_group(0).column(i).path_in_schema for i in range(m.num_columns)]; print(n) if k==list(F)[0] else 0
    for g in range(m.num_row_groups):
        q=m.row_group(g); s=q.column(n.index('source_id')).statistics
        w=[c for c in v if s.min<=c<=s.max]
        if w: print(g,len(w),'cands',[C.index(c) for c in C if s.min<=c<=s.max],{x[-22:]:round(q.column(i).total_compressed_size/1e6,2) for i,x in enumerate(n) if any(t in x for t in('source_id','_obs_time','_flux')) and 'rejected' not in x})
