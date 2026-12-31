# R3: Gaia DR4 light curve from the public file store (no account), only the pages of the file that hold this star (the whole columns would be 25 MB). Added after seeing Gaia's flag VARIABLE; not in the plan.
import runpy,pathlib,pickle,struct,numpy as np,pyarrow as pa
D=pathlib.Path(__file__).parent; X=runpy.run_path(str(D/'red-net.py')); get=X['get']; H=X['H']; I=6448574124256099328
G=runpy.run_path(str(D.parent/'random/follow-up-gaia-store.py')); G['find'].__globals__['get']=get; G['F'].read.__globals__['get']=get
def thrift(b,p=0): # compact struct -> dict, end
    def var(p):
        s=v=0
        while 1:
            c=b[p]; p+=1; v|=(c&127)<<s; s+=7
            if c<128: return v,p
    zz=lambda v:(v>>1)^-(v&1)
    def val(t,p):
        if t in(1,2): return t==1,p
        if t==3: return b[p],p+1
        if t in(4,5,6): v,p=var(p); return zz(v),p
        if t==7: return struct.unpack('<d',b[p:p+8])[0],p+8
        if t==8: n,p=var(p); return b[p:p+n],p+n
        if t in(9,10):
            h=b[p]; p+=1; n=h>>4
            if n==15: n,p=var(p)
            o=[]
            for _ in range(n): v,p=val(h&15,p); o.append(v)
            return o,p
        if t==12: return st(p)
        raise ValueError(t)
    def st(p):
        d={}; f=0
        while 1:
            h=b[p]; p+=1
            if h==0: return d,p
            if h>>4: f+=h>>4
            else: v,p=var(p); f=zz(v)
            d[f],p=val(h&15,p)
    return st(p)
def levels(b,n): # bit width 1, RLE hybrid
    o=[]; p=0
    while len(o)<n:
        s=h=0
        while 1:
            c=b[p]; p+=1; h|=(c&127)<<s; s+=7
            if c<128: break
        if h&1: k=(h>>1); o+=list(np.unpackbits(np.frombuffer(b[p:p+k],'u1'),bitorder='little')); p+=k
        else: o+=[b[p]]*(h>>1); p+=1
    return np.array(o[:n],bool)
(k,n),f,g,C=G['find']('Photometry/EpochPhotometry',I); R=f.metadata.row_group(g); url=G['B']+k; import os
B=G['find'].__globals__['B']; url=B+k
sid=f.read_row_group(g,columns=['source_id'],use_threads=False)['source_id'].to_numpy(); w=np.flatnonzero(sid==I); a,z=w[0],w[-1]+1; print('rows',a,z,'contiguous',z-a==len(w))
# the footer names the place of each page (offset index)
h=get(url,'pages/end.bin',rng=(n-8,n-1)); L=struct.unpack('<I',h[:4])[0]; M=thrift(get(url,'pages/footer.bin',rng=(n-8-L,n-9)))[0]
def col(c):
    q=M[4][g][1][C.index(c)]; oi=thrift(get(url,f'pages/{c}_index.bin',rng=(q[4],q[4]+q[5]-1)))[0][1]; dt={5:'<f8',4:'<f4',2:'<i8'}[q[3][1]]; out=[]; N_=len(sid); st=[x[3] if 3 in x else 0 for x in oi]+[N_]
    for i,x in enumerate(oi):
        if st[i+1]<=a or st[i]>=z: continue
        b=get(url,f'pages/{c}_{x[1]}.bin',rng=(x[1],x[1]+x[2]-1)); d,e=thrift(b); assert 5 in d and d[5][2]==0,d; m=st[i+1]-st[i]
        u=pa.decompress(b[e:e+d[3]],decompressed_size=d[2],codec='zstd',asbytes=True); l=struct.unpack('<I',u[:4])[0]; ok=levels(u[4:4+l],m); v=np.full(m,np.nan,dtype=dt); v[ok]=np.frombuffer(u[4+l:],dt)[:ok.sum()]; out.append(v[max(0,a-st[i]):z-st[i]])
    return np.concatenate(out)
o={c:col(c) for c in ('g_obs_time','g_flux','g_flux_error','bp_obs_time','bp_flux','bp_flux_error','rp_obs_time','rp_flux','rp_flux_error')}
pickle.dump(o,open(H/'R3_epoch.pkl','wb')); print({c:(len(v),np.isfinite(v).sum(),np.nanmedian(v)) for c,v in o.items()}); print('MB',X['total']()/1e6)
