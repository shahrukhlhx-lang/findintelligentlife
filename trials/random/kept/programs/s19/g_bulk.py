# g_bulk.py meta <dr3.csv> <GaiaSource|EpochPhotometry> : which files and row groups of the public Gaia DR4 store hold the sources of our circle (from their source_id, which is a place on the sky)
# g_bulk.py src <dr3.csv> ra dec radius out.npz : source table of the circle, needed columns only, by byte ranges
import re,sys,io,csv,pickle,numpy as np,pyarrow.parquet as pq
from net import *
S='https://gaia-dr4.eu-1.cdn77-storage.com/Gaia/gdr4/'; BASE={'GaiaSource':S+'GaiaSource/','EpochPhotometry':S+'Photometry/EpochPhotometry/'}
class H(io.RawIOBase):
    def __init__(s,u,n): s.u=u; s.n=n; s.p=0; s.b=0
    def readable(s): return True
    def seekable(s): return True
    def seek(s,o,w=0): s.p={0:o,1:s.p+o,2:s.n+o}[w]; return s.p
    def tell(s): return s.p
    def size(s): return s.n
    def read(s,n=-1):
        n=s.n-s.p if n<0 else min(n,s.n-s.p)
        if n<=0: return b''
        b=get(s.u,release='Gaia DR4 file store',note='byte range',headers={'Range':f'bytes={s.p}-{s.p+n-1}'})
        if b is None: raise IOError('no answer')
        s.p+=len(b); s.b+=len(b); return b
def region(i): return '%X'%(i>>59)+''.join(str((i>>(57-2*k))&3) for k in range(12))
def sizes(kind):
    if kind=='EpochPhotometry': t=(HERE/'epsizes.txt').read_text()
    else: t=get(BASE[kind]+'_data_file_sizes.txt',None,'raw/src_sizes.txt','Gaia DR4 file store','file list').decode()
    return [(l.split()[0].removeprefix('./'),int(l.split()[1])) for l in t.splitlines() if 'region=' in l and len(l.split())==2]
def ids(f): return np.array(sorted(int(r['source_id']) for r in csv.DictReader(open(f))),dtype=np.int64)
def groups(kind,I):
    pix=np.unique(I>>41); out=[]                       # healpix level 9
    regs={region(int(i)) for i in I}
    for k,n in sizes(kind):
        r=re.search('region=([^/]*)',k).group(1)
        if any(q.startswith(r) for q in regs):
            c=HERE/'raw'/('meta_'+k.replace('/','_')+'.pkl')
            if c.exists(): rg=pickle.loads(c.read_bytes())
            else:
                m=pq.ParquetFile(H(BASE[kind]+k,n)).metadata; j=[m.schema.column(x).path for x in range(m.num_columns)].index('source_id'); rg=[]
                for g in range(m.num_row_groups):
                    s=m.row_group(g).column(j).statistics; rg.append((s.min if s else None,s.max if s else None,m.row_group(g).num_rows,{m.row_group(g).column(x).path_in_schema:m.row_group(g).column(x).total_compressed_size for x in range(m.num_columns)}))
                c.parent.mkdir(exist_ok=True); c.write_bytes(pickle.dumps(rg))
            for g,(a,b,nr,z) in enumerate(rg):
                if a is None or np.any((pix>=(a>>41))&(pix<=(b>>41))): out.append((k,n,g,a,b,nr,z))
    return out
COL='source_id ra dec parallax parallax_error pmra pmra_error pmdec pmdec_error ruwe phot_g_mean_mag bp_rp phot_g_n_obs phot_variable_flag phot_variable_best_class radial_velocity ipd_frac_multi_peak classprob_dsc_combmod_galaxy classprob_dsc_combmod_quasar'.split()
if __name__=='__main__':
    I=ids(sys.argv[2])
    if sys.argv[1]=='meta':
        for k,n,g,a,b,nr,z in groups(sys.argv[3],I):
            cs=COL if sys.argv[3]=='GaiaSource' else [c for c in z if c.split('.')[0] in('source_id','g_obs_time','g_flux','g_flux_error')]
            print(k,n//10**6,'MB group',g,'rows',nr,'ours',int(((I>=a)&(I<=b)).sum()),'needed MB %.1f'%(sum(z.get(c,0) for c in cs)/1e6))
        print(list(z)[:60])
    else:
        ra,de,r=map(float,sys.argv[3:6]); T={c:[] for c in COL}
        for k,n,g,a,b,nr,z in groups('GaiaSource',I):
            if ((I>=a)&(I<=b)).sum()<100: print('left out',k,g); continue
            t=pq.ParquetFile(H(BASE['GaiaSource']+k,n)).read_row_group(g,columns=COL,use_threads=False)
            x,y=t['ra'].to_numpy(),t['dec'].to_numpy(); d=2*np.degrees(np.arcsin(np.sqrt(np.sin(np.radians(y-de)/2)**2+np.cos(np.radians(y))*np.cos(np.radians(de))*np.sin(np.radians(x-ra)/2)**2))); m=d<r
            for c in COL:
                v=t[c].to_pylist(); T[c]+=[v[i] for i in np.flatnonzero(m)]
            print(k,g,int(m.sum()))
        with open(HERE/sys.argv[6],'w',newline='') as f:
            w=csv.writer(f); w.writerow(COL); w.writerows(['' if v is None else v for v in q] for q in zip(*[T[c] for c in COL]))
        print('rows',len(T['ra']))
