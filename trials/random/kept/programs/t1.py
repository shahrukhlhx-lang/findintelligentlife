from gaiabulk import *
s=1535995345751862272; print(region(s)); F=files(s); print(F)
f=pq.ParquetFile(H(*F[0])); m=f.metadata; print(m.num_rows,m.num_row_groups,BYTES); print(f.schema_arrow)
g=m.row_group(0)
for i in range(g.num_columns):
    c=g.column(i); print(c.path_in_schema,c.total_compressed_size, c.statistics.min if c.statistics else None, c.statistics.max if c.statistics else None)
