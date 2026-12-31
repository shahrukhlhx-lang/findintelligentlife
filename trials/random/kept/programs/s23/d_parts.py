# d_parts.py : footers of the region files: which row groups hold source_ids of our sky pixels, and how many MB are the columns? Every request is written to queries.csv
import csv,datetime,pathlib,re,pyarrow.parquet as pq,sys
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parent)); import gaiabulk as G; from fetch import log; from b_files import nest,R,D,region
import math
H=pathlib.Path(__file__).resolve().parent
class HL(G.H):
    def read(s,n=-1):
        p=s.p; b=super().read(n)
        if b: log(datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),s.u,'',206,len(b),'Gaia DR4 EpochPhotometry','',f'bytes {p}-{p+len(b)-1}')
        return b
P=sorted({nest(R+i*.005/math.cos(math.radians(D)),D+j*.005) for i in range(-40,41) for j in range(-40,41) if math.hypot(i,j)<=41})
def files(): return [(l.split('\t')[0][2:],int(l.split('\t')[1])) for l in open(H/'epsizes.txt') if 'region=710202/' in l]
def hit(lo,hi): return any(lo<=((p+1)<<35)-1 and hi>=(p<<35) for p in P)
if __name__=='__main__':
    out=[]
    for k,n in files():
        f=pq.ParquetFile(HL(k,n)); m=f.metadata; g0=m.row_group(0); c=[g0.column(i).path_in_schema for i in range(g0.num_columns)]; s=c.index('source_id')
        a=[(m.row_group(i).column(s).statistics.min,m.row_group(i).column(s).statistics.max) for i in range(m.num_row_groups)]
        print(k[-28:],m.num_row_groups,'groups',a[0][0]>>35,a[-1][1]>>35,flush=True)
        for i,(lo,hi) in enumerate(a):
            if hit(lo,hi):
                g=m.row_group(i); z={x:g.column(j).total_compressed_size/1e6 for j,x in enumerate(c)}; out.append((k,n,i)); print('  group',i,g.num_rows,{x:round(v,2) for x,v in z.items() if v>.3},'all',round(sum(z.values()),1))
    with open(H/'parts.csv','w',newline='') as o: csv.writer(o).writerows(out)
    print(len(out),'groups; MB so far',G.BYTES[0]/1e6)
