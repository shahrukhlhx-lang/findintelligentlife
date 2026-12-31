# reads only the pages of a Gaia parquet file that hold one star, for list columns (spectra): own small reader of the page index. page(find-result, source_id, columns) -> dict of lists
import struct,numpy as np,pyarrow as pa
def thrift(b,p=0): # generic compact protocol: struct -> {field: value}
    def uv():
        nonlocal p; r=s=0
        while 1:
            x=b[p]; p+=1; r|=(x&127)<<s; s+=7
            if x<128: return r
    zz=lambda:(lambda u:(u>>1)^-(u&1))(uv())
    def val(t):
        nonlocal p
        if t in(1,2): return t==1
        if t==3: p+=1; return b[p-1]
        if t in(4,5,6): return zz()
        if t==7: p+=8; return struct.unpack('<d',b[p-8:p])[0]
        if t==8: n=uv(); p+=n; return bytes(b[p-n:p])
        if t in(9,10):
            h=b[p]; p+=1; n=h>>4; e=h&15; n=uv() if n==15 else n
            if e in(1,2):
                p+=n; return [x==1 for x in b[p-n:p]]
            return [val(e) for _ in range(n)]
        if t==12:
            o={}; f=0
            while 1:
                h=b[p]; p+=1
                if h==0: return o
                f=f+(h>>4) if h>>4 else zz(); o[f]=val(h&15)
        raise ValueError(t)
    return val(12),p
def rle(b,w,n): # hybrid run length / bit packed
    o=np.empty(n,int); i=p=0
    while i<n:
        h=s=0
        while 1:
            x=b[p]; p+=1; h|=(x&127)<<s; s+=7
            if x<128: break
        if h&1:
            c=(h>>1)*8; k=np.unpackbits(np.frombuffer(b[p:p+(h>>1)*w],np.uint8),bitorder='little').reshape(-1,w); p+=(h>>1)*w; v=k@(1<<np.arange(w)); m=min(c,n-i); o[i:i+m]=v[:m]; i+=m
        else: m=min(h>>1,n-i); by=(w+7)//8; o[i:i+m]=int.from_bytes(b[p:p+by],'little'); p+=by; i+=m
    return o
CO={1:'snappy',2:'gzip',4:'brotli',6:'zstd',7:'lz4_raw'}; TY={1:'<i4',2:'<i8',4:'<f4',5:'<f8'}
def page(r,rows,cols):
    (k,n),f,g,C=r; F=f.reader if hasattr(f,'reader') else None; io=page.F(k,n); io.seek(n-65536); tail=io.read(65536); L=struct.unpack('<I',tail[-8:-4])[0]
    if L+8>len(tail): io.seek(n-L-8); foot=io.read(L)
    else: foot=tail[-8-L:-8]
    M,_=thrift(foot); G=M[4][g]; out={}
    def rd(a,m):
        if a>=n-65536: return tail[a-(n-65536):a-(n-65536)+m]
        io.seek(a); return io.read(m)
    for c in cols:
        cc=G[1][C.index(c)]; md=cc[3]; ty,codec=md[1],md[4]; oi,_=thrift(rd(cc[4],cc[5])); P=oi[1]; first=np.array([p.get(3,0) for p in P]); dic=None
        de=lambda b,m,cd: b if cd==0 or not m else pa.Codec(CO[cd]).decompress(b,m).to_pybytes()
        if 11 in md and md[11]:
            b=rd(md[11],P[0][1]-md[11]); h,q=thrift(b); dic=np.frombuffer(de(b[q:q+h[3]],h[2],codec),TY[ty])
        res={}
        for j in sorted({int(np.searchsorted(first,x,'right')-1) for x in rows}):
            b=rd(P[j][1],P[j][2]); h,q=thrift(b); body=b[q:q+h[3]]; mr=len(md[3])>1
            if h[1]==0: d=h[5]; N=d[1]; enc=d[2]; body=de(body,h[2],codec)
            else:
                d=h[8]; N=d[1]; enc=d[4]; rl,dl=d[6],d[5]; lev=body[:rl+dl]; body=de(body[rl+dl:],h[2]-rl-dl,codec) if d.get(7,True) else body[rl+dl:]
            if not mr: rep=None; dfl=None; pos=0; raise ValueError('flat')
            mxd=page.maxdef(f,C.index(c)); w=int(mxd).bit_length()
            if h[1]==0: a=struct.unpack('<I',body[:4])[0]; rep=rle(body[4:4+a],1,N); pos=4+a; a=struct.unpack('<I',body[pos:pos+4])[0]; dfl=rle(body[pos+4:pos+4+a],w,N); body=body[pos+4+a:]
            else: rep=rle(lev[:rl],1,N); dfl=rle(lev[rl:],w,N) if w else np.zeros(N,int)
            nv=int((dfl==mxd).sum()); dt=np.dtype(TY[ty])
            if enc==0: v=np.frombuffer(body[:nv*dt.itemsize],dt)
            elif enc==9: v=np.frombuffer(body[:nv*dt.itemsize],np.uint8).reshape(dt.itemsize,nv).T.copy().view(dt).ravel()
            elif enc in(2,8): v=dic[rle(body[1:],body[0],nv)]
            else: raise ValueError(f'encoding {enc}')
            st=np.flatnonzero(rep==0); cum=np.r_[0,np.cumsum(dfl==mxd)]; en=np.r_[st[1:],N]
            for u,(a,z) in enumerate(zip(st,en)): res[int(first[j])+u]=v[cum[a]:cum[z]]
        out[c]=res
    return out
page.maxdef=lambda f,i:f.schema.column(i).max_definition_level
