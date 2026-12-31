# small BP/RP spectra of Gaia DR4 from the public file store, only the pages with the asked star; every star of the same page is kept too. Usage: red-xp.py name=source_id ...
import runpy,pathlib,pickle,struct,sys,io,contextlib,numpy as np,pyarrow as pa
D=pathlib.Path(__file__).resolve().parent
src=(D/'red-epoch.py').read_text(); src=src[:src.index("(k,n),f,g,C=")]; E={'__file__':str(D/'red-epoch.py')}; exec(compile(src,'red-epoch','exec'),E)
get,G,thrift,X,H=E['get'],E['G'],E['thrift'],E['X'],E['H']; B=G['find'].__globals__['B']
def hybrid(b,n,w): # RLE/bit-packed levels
    o=[]; p=0; c=0
    while c<n:
        s=h=0
        while 1:
            q=b[p]; p+=1; h|=(q&127)<<s; s+=7
            if q<128: break
        if h&1: k=h>>1; v=np.unpackbits(np.frombuffer(b[p:p+k*w],'u1'),bitorder='little').reshape(-1,w)@(1<<np.arange(w)); p+=k*w
        else: v=np.full(h>>1,b[p]); p+=1
        o.append(v); c+=len(v)
    return np.concatenate(o)[:n]
def star(i):
    r=G['find']('Spectroscopy/XpContinuousMeanSpectrum',i)
    if not r: return None
    (k,n),f,g,C=r; R=f.metadata.row_group(g); url=B+k; t=k.split('/')[-1][:-8]; sid=f.read_row_group(g,columns=['source_id'],use_threads=False)['source_id'].to_numpy(); w=np.flatnonzero(sid==i)
    if not len(w): return None
    a=w[0]; h=get(url,f'xp/{t}_end.bin',rng=(n-8,n-1)); L=struct.unpack('<I',h[:4])[0]; M=thrift(get(url,f'xp/{t}_footer.bin',rng=(n-8-L,n-9)))[0]; out={}
    for c in('bp_coefficients','bp_coefficient_errors','rp_coefficients','rp_coefficient_errors'):
        j=[x.split('.')[0] for x in C].index(c); q=M[4][g][1][j]; oi=thrift(get(url,f'xp/{t}_{g}_{c}_ix.bin',rng=(q[4],q[4]+q[5]-1)))[0][1]; st=[x[3] if 3 in x else 0 for x in oi]+[len(sid)]; e=[m for m in range(len(oi)) if st[m]<=a<st[m+1]][0]; x=oi[e]
        b=get(url,f'xp/{t}_{g}_{c}_{e}.bin',rng=(x[1],x[1]+x[2]-1)); d,p=thrift(b); assert 5 in d and d[5][2]==0; m=d[5][1]; u=pa.decompress(b[p:p+d[3]],decompressed_size=d[2],codec='zstd',asbytes=True)
        l=struct.unpack('<I',u[:4])[0]; rep=hybrid(u[4:4+l],m,1); u=u[4+l:]; l=struct.unpack('<I',u[:4])[0]; de=hybrid(u[4:4+l],m,2); v=np.frombuffer(u[4+l:],{5:'<f8',4:'<f4'}[q[3][1]]).astype(float); full=np.full(m,np.nan); full[de==2]=v[:(de==2).sum()]; ix=np.flatnonzero(rep==0); P=np.split(full,ix[1:])
        for s,y in zip(sid[st[e]:st[e+1]],P):
            if np.isfinite(y).all() and len(y)>10: out.setdefault(int(s),{})[c]=y
    return out
if __name__=='__main__':
    o=H/'xp_pages.pkl'; A=pickle.load(open(o,'rb')) if o.exists() else {}
    for z in sys.argv[1:]:
        n,i=z.split('='); i=int(i)
        if n in A: continue
        try: s=star(i)
        except Exception as x: print(n,'failed',repr(x)[:200]); continue
        if not s: print(n,'no spectrum in the store'); continue
        s={k:v for k,v in s.items() if len(v)==4}; A[n]=(i,s); pickle.dump(A,open(o,'wb')); print(n,i in s,len(s),'stars in the page; MB',round(X['total']()/1e6,1),flush=True)
