# meta.py : how the DR4 light-curve file is built (from the footer already kept), and which row group holds how many picked stars
import csv,collections; from bulk import *
k=[f for f in files(2047767740188488576) if '001_023' in f[0]][0]; m=pq.ParquetFile(H(11,*k)); q=m.metadata; print(q); print(m.schema_arrow.types[:6])
for x in COL:
    c=q.row_group(0).column(q.schema.names.index(x)); print(x,c.has_offset_index,c.has_column_index,c.compression,c.encodings,c.total_compressed_size,c.num_values,c.data_page_offset,c.dictionary_page_offset)
P=list(csv.DictReader(open('picked.csv')))
for f in ('022','023','028','029'):
    m=pq.ParquetFile(H(11,*[f_ for f_ in files(2047767740188488576) if '001_'+f in f_[0]][0])).metadata
    for g in range(m.num_row_groups):
        s=m.row_group(g).column(1).statistics; print(f,g,collections.Counter(r['why'] for r in P if s.min<=int(r['source_id'])<=s.max))
