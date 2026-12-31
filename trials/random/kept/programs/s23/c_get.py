# c_get.py : star list (Gaia DR3, IRSA), ZTF object list DR24 (IRSA), and the G light curves of the two chosen pieces (DR4 store). Output stars.csv (raw/...), lc.npz
import csv,hashlib,numpy as np,pyarrow.parquet as pq; from e_blocks import *; from fetch import get
R,D=285.9258,-12.3291; T='https://irsa.ipac.caltech.edu/TAP/sync'
a=get(T,'raw/gaia3.csv','Gaia DR3 at IRSA',dict(FORMAT='csv',QUERY=f"SELECT source_id,ra,dec,parallax,parallax_error,pmra,pmdec,ruwe,phot_g_mean_mag,bp_rp,phot_variable_flag FROM gaia_dr3_source WHERE CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{R},{D},0.202))=1"),timeout=300)
print((a or b'')[:300].decode(),(a or b'').count(b'\n'))
z=get(T,'raw/ztf.csv','ZTF objects DR24',dict(FORMAT='csv',QUERY=f"SELECT oid,ra,dec,filtercode,ngoodobs,medianmag,magrms,medmagerr,chisq,minmag,maxmag FROM ztf_objects_dr24 WHERE CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{R},{D},0.202))=1 AND ngoodobs>=5"),timeout=300)
print((z or b'')[:300].decode(),(z or b'').count(b'\n'))
if a:
    ids=np.array(sorted(int(r['source_id']) for r in csv.DictReader(open(H/'raw/gaia3.csv'))),dtype=np.int64); A=[]
    for k,n,i in list(csv.reader(open(H/'parts.csv'))):
        if (k[-11:-8],i) not in (('005','0'),('006','0')): continue
        t=pq.ParquetFile(HB(k,int(n))).read_row_group(int(i),columns=['source_id','g_obs_time','g_flux','g_flux_error'],use_threads=False); s=t['source_id'].to_numpy(); m=np.isin(s,ids); A.append([t[c].to_numpy()[m] for c in ('source_id','g_obs_time','g_flux','g_flux_error')]); print(k[-28:],i,m.sum(),'rows',len(set(s[m])),'stars',G.BYTES[0]/1e6,'MB',flush=True)
    A=[np.concatenate(q) for q in zip(*A)]; np.savez_compressed(H/'lc.npz',sid=A[0],t=A[1],f=A[2],e=A[3]); print('stars in list',len(ids),'with light curve',len(set(A[0])))
