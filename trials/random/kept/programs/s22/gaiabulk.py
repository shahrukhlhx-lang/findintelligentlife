import urllib.request, io, os, re, pyarrow.parquet as pq, pyarrow as pa, pickle
D='./data/'
import pathlib
URL='https://gaia-dr4.eu-1.cdn77-storage.com/Gaia/gdr4/Photometry/EpochPhotometry/'
BYTES=[0]
class H(io.RawIOBase):
    def __init__(s,k,n): s.u=URL+k; s.n=n; s.p=0
    def readable(s): return True
    def seekable(s): return True
    def seek(s,o,w=0): s.p={0:o,1:s.p+o,2:s.n+o}[w]; return s.p
    def tell(s): return s.p
    def size(s): return s.n
    def read(s,n=-1):
        if n<0: n=s.n-s.p
        n=min(n,s.n-s.p)
        if n<=0: return b''
        r=urllib.request.Request(s.u,headers={'Range':f'bytes={s.p}-{s.p+n-1}'})
        for t in range(4):
            try: b=urllib.request.urlopen(r,timeout=90).read(); break
            except Exception as e: err=e; print(s.u,e)
        else: raise err
        s.p+=len(b); BYTES[0]+=len(b); return b
def region(sid):
    b=sid>>59; return '%X'%b+''.join(str((sid>>(57-2*i))&3) for i in range(12))
def files(sid):
    q=region(sid); o=[]
    for l in open(D+'epsizes.txt'):
        k,n=l.split('\t'); r=re.search('region=([^/]*)',k).group(1)
        if q.startswith(r): o.append((k[2:],int(n)))
    return o
