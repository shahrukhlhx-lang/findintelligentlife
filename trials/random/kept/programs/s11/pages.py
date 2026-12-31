"""pages.py <shot> <picked.csv> : Gaia DR4 light curves of a few stars out of the big public DR4 files, reading only the pages (blocks of about 20000 rows) that hold them.
Steps: bisect files by source_id (footers), read the small source_id column, read the page list (offset index), fetch those pages, unpack them (parquet data page v1, ZSTD, PLAIN). Result sNN/lc.npz. Checked against pyarrow in test()."""
import struct,pyarrow as pa; from bulk import *
class T: # thrift compact reader, only what page headers and offset indexes need
    def __init__(s,b): s.b=b; s.p=0
    def u(s):
        r=k=0
        while 1:
            c=s.b[s.p]; s.p+=1; r|=(c&127)<<k; k+=7
            if c<128: return r
    def z(s): n=s.u(); return (n>>1)^-(n&1)
    def val(s,t):
        if t in(1,2): return t==1
        if t==3: s.p+=1; return s.b[s.p-1]
        if t in(4,5,6): return s.z()
        if t==7: s.p+=8; return struct.unpack('<d',s.b[s.p-8:s.p])[0]
        if t==8: n=s.u(); s.p+=n; return s.b[s.p-n:s.p]
        if t in(9,10):
            h=s.b[s.p]; s.p+=1; n=h>>4; n=s.u() if n==15 else n; e=h&15; return [s.val(e) if e not in(1,2) else s.val(3) for _ in range(n)]
        if t==12: return s.st()
        raise ValueError(t)
    def st(s):
        o={}; f=0
        while 1:
            h=s.b[s.p]; s.p+=1
            if h==0: return o
            f=f+(h>>4) if h>>4 else s.z(); o[f]=s.val(h&15)
DT={'g_obs_time':'<f8','g_flux':'<f4','g_flux_error':'<f4','bp_flux':'<f4','rp_flux':'<f4'}
def decode(b,dt,rows):
    t=T(b); h=t.st(); d=b[t.p:t.p+h[3]]; d=pa.Codec('zstd').decompress(d,h[2]).to_pybytes(); assert 5 in h,'not a v1 page'; n=h[5][1]; assert n==rows,(n,rows)
    L=struct.unpack('<i',d[:4])[0]; lv=d[4:4+L]; v=np.frombuffer(d[4+L:],dt); D=np.zeros(0,bool); q=T(lv)
    while len(D)<n:
        k=q.u()
        if k&1: m=(k>>1); D=np.r_[D,np.unpackbits(np.frombuffer(lv[q.p:q.p+m],np.uint8),bitorder='little').astype(bool)]; q.p+=m
        else: D=np.r_[D,np.full(k>>1,bool(lv[q.p]))]; q.p+=1
    D=D[:n]; o=np.full(n,np.nan); o[D]=v; return o
def run(n,ids,cols=('g_obs_time','g_flux','g_flux_error'),out='lc.npz'):
    I=np.array(sorted({int(i) for i in ids}),dtype=np.int64); F=[]
    for i in I:
        for f in files(int(i)):
            if f not in F: F.append(f)
    M={}; res=[]
    def rng(j):
        if j not in M: m=pq.ParquetFile(H(n,*F[j])); q=m.metadata; M[j]=(m,[(q.row_group(g).column(1).statistics.min,q.row_group(g).column(1).statistics.max) for g in range(q.num_row_groups)])
        return M[j][1][0][0],M[j][1][-1][1]
    need={}
    for i in I:
        a,b=0,len(F)-1
        while a<b:
            c=(a+b)//2
            if rng(c)[1]<i: a=c+1
            else: b=c
        rng(a); g=[k for k,(p,q) in enumerate(M[a][1]) if p<=i<=q]
        if g: need.setdefault((a,g[0]),[]).append(i)
        else: print('not in the files',i)
    for (j,g),J in need.items():
        m=M[j][0]; k=F[j][0]; rg=m.metadata.row_group(g); s=m.read_row_group(g,columns=['source_id'],use_threads=False)['source_id'].to_numpy(); w=np.flatnonzero(np.isin(s,J)); got=[s[w]]
        for c in cols:
            col=rg.column(rg_index(m,c)); raw=ends(n,k,m,rg,c); P=[(x[1],x[2],x.get(3,0)) for x in raw]; st=np.array([p[2] for p in P]+[rg.num_rows]); v=np.full(len(w),np.nan); pg=np.searchsorted(st,w,side='right')-1
            for u in np.unique(pg): v[pg==u]=decode(piece(n,k,P[u][0],P[u][1]),DT[c],st[u+1]-st[u])[w[pg==u]-st[u]]
            got.append(v)
        res.append(got); print(k[-20:],'group',g,'stars',len(J),'rows',len(w),'MB so far %.1f'%(total()/1e6),flush=True)
    o=[np.concatenate(x) for x in zip(*res)]; np.savez_compressed(W/f's{n}/{out}',sid=o[0],**{dict(g_obs_time='t',g_flux='f',g_flux_error='e').get(c,c):x for c,x in zip(cols,o[1:])}); print('curves',len(set(o[0])),'of',len(I),'measurements',len(o[0]))
def rg_index(m,c): return m.metadata.schema.names.index(c)
def ends(n,k,m,rg,c): # the page list; its address stands in the raw footer: parsed here, because pyarrow does not give it
    size=[f for f in files_all if f[0]==k]; size=size[0][1]
    t=piece(n,k,size-65536,65536); L=struct.unpack('<I',t[-8:-4])[0]; meta=T(t[-8-L:-8]).st(); 
    g=[x for x in meta[4] if x[3]==rg.num_rows and x[2]==rg.total_byte_size][0]; cc=g[1][rg_index(m,c)]; return T(piece(n,k,cc[4],cc[5])).st()[1]
files_all=[(l.split('\t')[0][2:],int(l.split('\t')[1])) for l in open('./data/epsizes.txt')]
def lcs(n,out='lc.npz'):
    z=np.load(W/f's{n}/{out}'); o=np.lexsort((z['t'],z['sid'])); s=z['sid'][o]; L={}
    for i in np.split(o,np.flatnonzero(np.diff(s))+1):
        i=i[np.isfinite(z['t'][i])&(z['f'][i]>0)]; 
        if len(i): L[str(z['sid'][i[0]])]=(z['t'][i],z['f'][i],z['e'][i])
    return L
if __name__=='__main__': run(sys.argv[1],[r['source_id'] for r in csv.DictReader(open(sys.argv[2]))])
