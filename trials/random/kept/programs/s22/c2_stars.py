# c2_stars.py [go] : star list straight from the DR4 file store (GaiaSource, region 613), because ESA and Heidelberg answer 503. Without "go" only the footer is read.
import sys,csv,pathlib,numpy as np
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parent)); import gaiabulk as G,pyarrow.parquet as pq
G.URL='https://gaia-dr4.eu-1.cdn77-storage.com/Gaia/gdr4/GaiaSource/'
import e_blocks as B; from d_parts import hit
f=pq.ParquetFile(B.HB('data/region=613/sector_001/GaiaSource_613_001_001.parquet',262075251)); m=f.metadata; g0=m.row_group(0); c=[g0.column(i).path_in_schema for i in range(g0.num_columns)]; s=c.index('source_id')
C=['source_id','ra','dec','parallax','parallax_error','pmra','pmdec','ruwe','phot_g_mean_mag','phot_bp_mean_mag','phot_rp_mean_mag']; print(m.num_row_groups,'groups',m.num_rows,'rows',len(c),'columns'); need=[]
for i in range(m.num_row_groups):
    st=m.row_group(i).column(s).statistics
    if hit(st.min,st.max): need.append(i); print('group',i,m.row_group(i).num_rows,'rows, our columns MB',round(sum(m.row_group(i).column(c.index(x)).total_compressed_size for x in C)/1e6,1))
if sys.argv[1:]==['go']:
    out=[]
    for i in need:
        t=f.read_row_group(i,columns=C,use_threads=False); ra,de=t['ra'].to_numpy(),t['dec'].to_numpy(); k=np.flatnonzero(np.hypot((ra-198.6280)*np.cos(np.radians(8.2451)),de-8.2451)<.2)
        for r in t.take(k).to_pylist(): out.append([r[x] for x in C])
    with open(B.H/'stars.csv','w',newline='') as o: w=csv.writer(o); w.writerow(C); w.writerows(out)
    print(len(out),'stars in the circle',G.BYTES[0]/1e6,'MB')
