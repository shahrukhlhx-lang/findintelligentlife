# Gaia DR4 file store (no account): finds the file and the row group that hold a star, by binary search over the footers. Prints the sizes. Raw blocks are kept.
import runpy,pathlib,io,re,sys,pyarrow.parquet as pq
N=runpy.run_path(str(pathlib.Path(__file__).with_name('follow-up-net.py'))); get=N['get']; R=N['R']
B='https://gaia-dr4.eu-1.cdn77-storage.com/Gaia/gdr4/'
class F(io.RawIOBase): # a file in the store, read in ranges
    def __init__(s,k,n): s.k=k; s.n=n; s.p=0
    def readable(s): return True
    def seekable(s): return True
    def tell(s): return s.p
    def size(s): return s.n
    def seek(s,o,w=0): s.p={0:o,1:s.p+o,2:s.n+o}[w]; return s.p
    def read(s,n=-1):
        n=min(s.n-s.p if n<0 else n,s.n-s.p)
        if n<=0: return b''
        b=get(B+s.k,f"store/{s.k.split('/')[-1]}_{s.p}_{n}.bin",rng=(s.p,s.p+n-1),tries=4,maxmb=60)
        if b is None: raise OSError('no answer')
        s.p+=len(b); return b
def region(i): return '%X'%(i>>59)+''.join(str((i>>(57-2*j))&3) for j in range(12))
def listing(prod):
    if prod=='Photometry/EpochPhotometry': return [(l.split('\t')[0][2:],int(l.split('\t')[1])) for l in open(N['ROOT']/'data/epsizes.txt')]
    return None
def files(prod,i):
    L=listing(prod); q=region(i); o=[]
    if L is None: # ask the store for the regions, longest prefix wins
        name=prod.split('/')[1]
        for n in range(1,14):
            b=get(f'https://gaia-dr4.eu-1.cdn77-storage.com/',f'store/list_{name}_{q[:n]}.xml',{'list-type':'2','max-keys':'1000','prefix':f'Gaia/gdr4/{prod}/data/region={q[:n]}/'}) if n>1 else b''
            k=re.findall(r'<Key>Gaia/gdr4/([^<]+)</Key>.*?<Size>(\d+)</Size>',(b or b'').decode(),re.S)
            if k: return [(a,int(z)) for a,z in k if a.endswith('.parquet')]
        return []
    return [(f'{prod}/{k}',n) for k,n in L if q.startswith(re.search('region=([^/]*)',k)[1])]
def stat(m,g,c): s=m.row_group(g).column(c).statistics; return s.min,s.max
def find(prod,i):
    L=files(prod,i); lo,hi=0,len(L)-1
    while lo<=hi:
        k=(lo+hi)//2; f=pq.ParquetFile(F(*L[k])); m=f.metadata; g0=m.row_group(0); C=[g0.column(j).path_in_schema for j in range(g0.num_columns)]; c=C.index('source_id')
        a=stat(m,0,c)[0]; b=stat(m,m.num_row_groups-1,c)[1]
        if i<a: hi=k-1
        elif i>b: lo=k+1
        else:
            for g in range(m.num_row_groups):
                x=stat(m,g,c)
                if x[0]<=i<=x[1]: return L[k],f,g,C
            return None
    return None
S={'blue1':5948368081061985536,'blue2':5948269606056328704,'blue0':5948552249243427456,'look2':140728898420995584,'look9':220278465909473408}
if __name__=='__main__':
    for prod,who in (('Photometry/EpochPhotometry',('blue1','blue2')),('Spectroscopy/XpContinuousMeanSpectrum',('blue1','blue2','blue0','look9')),('Spectroscopy/RvsEpochParametersSingle',('look2',)),('Spectroscopy/RvsTwoBodyOrbit',('look2',))):
        for w in who:
            r=find(prod,S[w])
            if not r: print(prod,w,'not found',len(files(prod,S[w])),'files'); continue
            (k,n),f,g,C=r; G=f.metadata.row_group(g); z={c:round(G.column(j).total_compressed_size/1e6,2) for j,c in enumerate(C)}; col=G.column(0)
            print(prod,w,k[-40:],'group',g,'of',f.metadata.num_row_groups,'rows',G.num_rows,'page index',col.has_offset_index,{c:v for c,v in z.items() if v>.05},round(sum(z.values()),1),'MB; so far',round(N['total']()/1e6,1),flush=True)
