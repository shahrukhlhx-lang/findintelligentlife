# e_blocks.py : reads pieces of a file in the DR4 store; every raw block is kept in raw/blocks and used again when present
import csv,datetime,pathlib,sys,hashlib,numpy as np,pyarrow.parquet as pq
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parent)); import gaiabulk as G; from fetch import log
H=pathlib.Path(__file__).resolve().parent; (H/'raw/blocks').mkdir(parents=True,exist_ok=True)
class HB(G.H):
    def read(s,n=-1):
        if n<0: n=s.n-s.p
        n=min(n,s.n-s.p); p=s.p; f=H/f'raw/blocks/{s.u.split("/")[-1]}_{p}_{n}.bin'
        if n>0 and f.exists(): s.p+=n; return f.read_bytes()
        b=super().read(n)
        if b: f.write_bytes(b); log(datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),s.u,'',206,len(b),'Gaia DR4 EpochPhotometry',str(f.relative_to(H)),f'bytes {p}-{p+len(b)-1}')
        return b
