"""bulk.py <shot> <list.csv with source_id> [go] : Gaia DR4 light curves from the public DR4 file store (parquet), because the ESA data server failed three times.
Reads only the table ends (footers) and the G columns of the row groups that hold our sources. Every piece read is kept untouched in sNN/raw/ and logged. Without 'go' it only counts bytes."""
import sys,csv,io,os,pickle; sys.path.insert(0,str(__import__('pathlib').Path(__file__).parent.parent)); from lib import *; import numpy as np,pyarrow.parquet as pq
from gaiabulk import files,URL
class H(io.RawIOBase):
    def __init__(s,n,k,size,dry=False): s.n_,s.k,s.n,s.p,s.dry=n,k,size,0,dry
    def readable(s): return True
    def seekable(s): return True
    def seek(s,o,w=0): s.p={0:o,1:s.p+o,2:s.n+o}[w]; return s.p
    def tell(s): return s.p
    def size(s): return s.n
    def read(s,m=-1):
        m=min(s.n-s.p if m<0 else m,s.n-s.p)
        if m<=0: return b''
        b=piece(s.n_,s.k,s.p,m); s.p+=len(b); return b
def piece(n,k,a,m):
    d=W/f's{n}/raw'; d.mkdir(exist_ok=True); f=d/f'{k.split("Photometry_")[-1][:-8]}_{a}_{m}.bin'
    if f.exists(): return f.read_bytes()
    L=W/f's{n}/queries.csv'
    if total()+m>240e6: raise SystemExit('download limit')
    for t in range(3):
        t0=time.time(); now=time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime()); b=b''
        try: r=urllib.request.urlopen(urllib.request.Request(URL+k,headers=dict(UA,Range=f'bytes={a}-{a+m-1}')),timeout=120); b=r.read(); code=str(r.status)
        except Exception as e: code=type(e).__name__+' '+str(e)[:80]
        ok=len(b)==m
        with L.open('a',newline='') as h: csv.writer(h).writerow((now,URL+k,f'Range bytes={a}-{a+m-1}',code if ok else code+' (short)',len(b),'%.1f'%(time.time()-t0),'Gaia DR4 epoch photometry',f'raw/{f.name}' if ok else '',''))
        if ok: f.write_bytes(b); f.chmod(0o444); return b
        time.sleep(3)
    raise SystemExit('three tries failed '+k)
COL=['source_id','g_obs_time','g_flux','g_flux_error']
if __name__=='__main__':
    n=sys.argv[1]; go='go' in sys.argv; I=np.array(sorted(int(r['source_id']) for r in csv.DictReader(open(sys.argv[2]))),dtype=np.int64); lo,hi=I[0],I[-1]
    F=[f for f in files(int(lo))]; 
    for i in (hi,): F+= [f for f in files(int(i)) if f not in F]
    print(len(I),'sources',lo,hi,len(F),'files')
    M={}
    def rng(j):
        if j not in M: m=pq.ParquetFile(H(n,*F[j])); q=m.metadata; c=q.schema.names.index('source_id'); M[j]=(m,[(q.row_group(g).column(c).statistics.min,q.row_group(g).column(c).statistics.max) for g in range(q.num_row_groups)])
        return M[j][1][0][0],M[j][1][-1][1]
    print('first file',rng(0),'groups',len(M[0][1]),'columns',M[0][0].metadata.schema.names[:30])
    a,b=0,len(F)-1   # files are ordered by source_id: halve until found
    while a<b:
        c=(a+b)//2
        if rng(c)[1]<lo: a=c+1
        else: b=c
    out=[]; tot=0; j=a
    while j<len(F) and rng(j)[0]<=hi:
        m,g=M[j]
        for k,(p,q) in enumerate(g):
            if q<lo or p>hi or not ((I>=p)&(I<=q)).any(): continue
            rg=m.metadata.row_group(k); s=sum(rg.column(x).total_compressed_size for x in range(rg.num_columns) if rg.column(x).path_in_schema in COL); tot+=s
            print(F[j][0][-20:],'group',k,'our sources',((I>=p)&(I<=q)).sum(),'MB %.1f'%(s/1e6),flush=True)
            if go:
                t=m.read_row_group(k,columns=COL,use_threads=False); s_=t['source_id'].to_numpy(); w=np.isin(s_,I); out.append([t[c].to_numpy()[w] for c in COL])
        j+=1
    print('MB for G columns %.1f'%(tot/1e6),'total so far %.1f'%(total()/1e6))
    if go: o=[np.concatenate(x) for x in zip(*out)]; np.savez_compressed(W/f's{n}/lc.npz',sid=o[0],t=o[1],f=o[2],e=o[3]); print('measurements',len(o[0]),'curves',len(set(o[0])))
