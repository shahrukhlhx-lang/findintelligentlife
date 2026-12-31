# b2_avail.py : how many sky pixels of the circle lie in each row group (footers only), and which Gaia and ZTF tables IRSA has
import csv,sys,pathlib,pyarrow.parquet as pq; import gaiabulk as G; from d_parts import HL,P; from fetch import get
H=pathlib.Path(__file__).resolve().parent
for k,n,i in csv.reader(open(H/'parts.csv')):
    g=pq.ParquetFile(HL(k,int(n))).metadata.row_group(int(i)); c={g.column(j).path_in_schema:g.column(j) for j in range(g.num_columns)}; s=c['source_id'].statistics; q=[p for p in P if s.min>>35<=p<=s.max>>35]; print(k[-28:],i,g.num_rows,'pixels',len(q),'of',len(P),'MB',round(sum(c[x].total_compressed_size for x in('source_id','g_obs_time','g_flux','g_flux_error'))/1e6,1))
b=get('https://irsa.ipac.caltech.edu/TAP/sync','raw/irsa_tables.csv','IRSA TAP schema today',dict(FORMAT='csv',QUERY="SELECT table_name FROM TAP_SCHEMA.tables WHERE table_name LIKE '%gaia%' OR table_name LIKE '%ztf_obj%' OR table_name LIKE '%spherex%'")); print((b or b'').decode())
