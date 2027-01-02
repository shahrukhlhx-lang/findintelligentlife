# Plan: pair-catch-plan.md. Without words: trial, one comparison star at a time plays our star; our file is not opened. "--ours": the two tests, run once.
import csv,pathlib,runpy,sys,io,contextlib,collections,importlib.util,numpy as np
D=pathlib.Path(__file__).resolve().parent; R=D.parents[1]/'data/candidates/pair/catch'; av=sys.argv; sys.argv=['x']
with contextlib.redirect_stdout(io.StringIO()): Q=runpy.run_path(str(D/'pair-ztf-own-test.py'),run_name='x')
sys.argv=av; ecl,season=Q['ecl'],Q['season']; sp_=importlib.util.spec_from_file_location('m',D/'pair-catch-measure.py'); m=importlib.util.module_from_spec(sp_); sp_.loader.exec_module(m); S=m.S; ME=m.ME; ID=list(S['id']); rng=np.random.default_rng(20270102); PER=6.92996
ZR={2018:16.692,2019:16.712,2020:16.721,2021:16.730,2022:16.745,2023:16.766,2024:16.784}; OURS='--ours' in sys.argv
RAW=list(csv.DictReader(open(R/'light.csv')))+(list(csv.DictReader(open(R/'light-ours.csv'))) if OURS else [])
def table(src,flt,col):
    q=[r for r in RAW if r['source']==src and r['filter']==flt]; F=sorted({r['file'] for r in q}); fi={f:i for i,f in enumerate(F)}; n=len(ID); M=np.full((len(F),n),np.nan); E=M.copy(); t=np.zeros(len(F)); lim=np.full(len(F),99.); js={s:j for j,s in enumerate(ID)}; ec={'m15':'e15','m10':'e10','m20':'e20'}[col]
    for r in q:
        i,j=fi[r['file']],js[r['star']]; t[i]=float(r['mjd']); lim[i]=float(r['maglimit'] or 99)
        if r[col]!='' : M[i,j]=float(r[col]); E[i,j]=float(r[ec])
    if not len(F): return None
    c=S['c']-S['c'][0]; B=np.c_[np.ones(n),c]; B=np.c_[B,S['g']-S['g'][0]] if src.startswith('catalina') else B; # Catalina: also a term in brightness (its one repair)
    use=(np.arange(n)>0)&(np.isfinite(M).mean(0)>.5); s=np.nanmedian(M-np.nanmedian(M[:,use],1)[:,None],0); W=np.full_like(M,np.nan); sc=np.full(len(F),9.); N=np.zeros(len(F),int)
    for it in range(6):
        for i in range(len(F)):
            f=use&np.isfinite(M[i])&np.isfinite(s); N[i]=f.sum()
            if N[i]<15: continue
            A=B[f]; y=M[i,f]-s[f]; w0=w=1/np.hypot(E[i,f],.01)
            for _ in range(8): b=np.linalg.lstsq(A*w[:,None],y*w,rcond=None)[0]; u=abs(y-A@b)*w0; w=w0*np.sqrt(np.minimum(1,1.5/np.maximum(u,1e-9)))
            z=y-A@b; sc[i]=1.4826*np.median(abs(z-np.median(z))); AtA=np.linalg.inv((A*w[:,None]**2).T@A); h=np.einsum('ij,jk,ik->i',A,AtA,A)*w**2; W[i]=M[i]-s-B@b; W[i,f]=z/(1-h)
        g=(N>=15)&(sc<.08)&((lim>=17.8)|(lim==99)); s=s+np.nan_to_num(np.nanmedian(W[g],0))
    W[~g]=np.nan; W[:,~np.isfinite(W).any(0)]=np.nan; return t[g],W[g],len(F),sc[g]
OFF={'atlas_haleakela':.3,'atlas_mauna_loa':.3,'catalina_bigelow':.3,'catalina_lemmon':.3,'atlas_sutherland':-.3,'atlas_rio_hurtado':0}
def nights(srcs,flt,col,say=False):
    T,K,Y=[],[],[]
    for k,a in enumerate(srcs):
        x=table(a,flt,col)
        if x is None: continue
        t,W,n,sc=x; d=np.floor(t-OFF[a])
        if say: print(f'   {a} {flt or "open"}: pictures {n}, kept {len(t)}, scatter of setting stars {np.median(sc):.3f}, nights',{int(u):len(set(d[season(t)==u])) for u in np.unique(season(t))})
        for u in np.unique(d): i=d==u; T.append(t[i].mean()); K.append(k); Y.append(np.nanmedian(W[i],0))
    return np.array(T),np.array(K),np.array(Y)
def full(t,k,y,lo,hi,drop=None,need=None):
    o=np.isfinite(y); t,k,y=t[o],k[o],y[o]; s=season(t); o=(s>=lo)&(s<=hi)&(k!=(-1 if drop is None else drop)); t,k,y,s=t[o],k[o],y[o],s[o]
    c=collections.Counter(zip(k,s)); o=np.array([c[a,b]>=3 for a,b in zip(k,s)],bool)
    if not o.any(): return None
    k,y,s=k[o],y[o],s[o]; c=collections.Counter(s); o=np.array([c[a]>=8 for a in s],bool)
    if not o.any(): return None
    k,y,s=k[o],y[o],s[o]; U,KK=np.unique(s),np.unique(k); A=np.c_[(s[:,None]==U).astype(float),(k[:,None]==KK[1:]).astype(float)]
    if np.linalg.matrix_rank(A)<A.shape[1]: return None
    w=np.ones(len(y))
    for _ in range(12): b=np.linalg.lstsq(A*w[:,None],y*w,rcond=None)[0]; r=y-A@b; e=1.4826*np.median(abs(r))+1e-6; w=np.sqrt(np.minimum(1,1.5/np.maximum(abs(r)/e,1e-9)))
    return {int(u):float(v) for u,v in zip(U,b)}
def line(x,y):
    A=np.c_[np.ones(len(x)),x]; b=np.linalg.lstsq(A,y,rcond=None)[0]; r=y-A@b; return b[1]*6,6*np.sqrt((r@r)/max(len(x)-2,1)/((x-x.mean())**2).sum())
class T:
    def __init__(z,srcs,flt,lo,hi,a,b,must,atleast,col='m15',say=False):
        z.srcs,z.lo,z.hi,z.a,z.b,z.must,z.atleast=srcs,lo,hi,a,b,must,atleast; z.t,z.k,z.Y=nights(srcs,flt,col,say); z.ec=ecl(z.t); z.cmp=[j for j in np.flatnonzero(S['cmp']) if (f:=full(z.t,z.k,z.Y[:,j],lo,hi)) and all(y in f for y in must)]; z.V={}
        for dr in [None]+list(range(len(srcs)) if len(srcs)>1 else []): z.V[dr]={j:full(z.t,z.k,z.Y[:,j],lo,hi,dr) for j in z.cmp}
        z.spread=0; d=[z.D(z.Y[:,j],j) for j in z.cmp]; z.c=np.array([x[0] for x in d if x]); z.spread=1.4826*np.median(abs(z.c-np.median(z.c)))
    def D(z,y,j=None,dr=None,f=None):
        f=f or full(z.t,z.k,np.where(z.ec,np.nan,y),z.lo,z.hi,dr)
        if not f: return None
        x=[u for u in range(z.a,z.b+1) if u in f]; C=[v for i,v in z.V[dr].items() if i!=j and v and all(u in v for u in x)]
        if len(x)<z.atleast or any(u not in x for u in z.must) or len(C)<20: return None
        C=np.array([[v[u] for u in x] for v in C]); C=np.median(C-C.mean(1)[:,None],0); o=np.array([f[u] for u in x]); o=o-o.mean()-C+C.mean(); d,e=line(np.array(x,float),o); return d,e,x,o
    def study(z,y,j=None,B=60):
        r=z.D(y,j)
        if not r: return None
        d,e,x,o=r; X=np.array(x,float); J=np.array([line(np.delete(X,i),np.delete(o,i))[0] for i in range(len(x))]); n=len(x); jk=np.sqrt((n-1)/n*((J-J.mean())**2).sum()); L={}
        if len(z.srcs)>1:
            for k in range(len(z.srcs)): q=z.D(y,j,k); L[z.srcs[k]]=q and (q[0],max(q[1],z.spread))
        v=[q[0] for q in L.values() if q]; tl=(max(v)-min(v))/2 if v else 0
        yy=np.where(z.ec,np.nan,y); ok=np.flatnonzero(np.isfinite(yy)); s=season(z.t); G=collections.defaultdict(list); [G[z.k[i],s[i]].append(i) for i in ok]; G=[np.array(g) for g in G.values()]; bs=[]
        for _ in range(B):
            i=np.concatenate([g[rng.integers(0,len(g),len(g))] for g in G]); f=full(z.t[i],z.k[i],yy[i],z.lo,z.hi); q=f and z.D(None,j,None,f)
            if q: bs.append(q[0])
        P=dict(line=e,season_out=jk,telescope_out=tl,nights=float(np.std(bs)) if len(bs)>10 else 9,stars=z.spread); return d,max(P.values()),P,L,x,o
def verdict(z,r):
    if not r: return 'TOO ROUGH'
    d,E,P,L,x,o=r; Z,Ze=line(np.array(x,float),np.array([ZR[u] for u in x])); far=max(.6*Z-d,d-1.5*Z,0)/np.hypot(E,Ze); n=(abs(z.c)>=abs(d)).sum(); tel=all(q and q[0]>3*q[1] for q in L.values()) if L else True
    if d>5*E and n<=1: return ('CONFIRMED' if tel else 'FADING SEEN, ONE TELESCOPE DECIDES') if far<=3 else 'FADING SEEN, SIZE DIFFERS'
    return 'CONTRADICTED' if d+3*E<Z/2 and d<3*E else 'TOO ROUGH'
A4=['atlas_haleakela','atlas_mauna_loa','atlas_rio_hurtado','atlas_sutherland']; TESTS={'ATLAS o':(A4,'o',2017,2025,2018,2024,(2018,2024),6),'CATALINA Mt. Bigelow':(['catalina_bigelow'],'',2019,2025,2019,2024,(2020,2024),5)}
def show(n,z,r): d,E,P,L,x,o=r; print(f'   {n}: D = {d:+.3f} +- {E:.3f} ({d/E:.1f} E); seasons {dict(zip(x,np.round(o-o[0],3).tolist()))}; parts { {a:round(b,3) for a,b in P.items()} }; without one telescope { {a:(q and (round(q[0],3),round(q[1],3))) for a,q in L.items()} }; comparison stars as much {(abs(z.c)>=abs(d)).sum()} of {len(z.c)}')
if __name__=='__main__':
    for name,a in [(k,v) for k,v in TESTS.items() if not (len(sys.argv)>1 and sys.argv[-1] in('ATLAS','CATALINA')) or k.startswith(sys.argv[-1])]:
        print('\n##',name); z=T(*a,say=True); print(f'   comparison stars {len(z.cmp)}: change middle {np.median(z.c):+.3f}, spread {z.spread:.3f}, largest {np.sort(abs(z.c))[::-1][:5].round(3)}')
        if not OURS:
            s=season(z.t)
            for plant in (0,.09):
                V=collections.Counter(); ds=[]; es=[]
                for _ in range(200):
                    j=z.cmp[rng.integers(len(z.cmp))]; y=z.Y[:,j]+plant*(z.t-59500)/365.25/6+np.where(s<2021,.01,.03)*np.sin(2*np.pi*(z.t/PER+rng.random())); r=z.study(y,j,30); V[verdict(z,r)]+=1
                    if r: ds.append(r[0]); es.append(r[1])
                print(f'   trial, added {plant}: found middle {np.median(ds):+.3f} scatter {np.std(ds):.3f} usual E {np.median(es):.3f}; answers in % { {k:v/2 for k,v in V.items()} }',flush=True)
        else:
            y=z.Y[:,0]; r=z.study(y,None,300); v=verdict(z,r)
            if r: show('OURS',z,r)
            for col in('m10','m20'):
                q=T(*a,col=col); p=q.study(q.Y[:,0],None,100)
                if p: show('OURS, circle '+col,q,p)
                if v=='CONFIRMED' and not(p and p[0]>3*p[1]): v='FADING SEEN, BUT NOT WITH EVERY CIRCLE'
            print('   ANSWER',name+':',v)
