# Questions 1 and 2 of pair-ztf-own-plan.md from our own measuring. "--plant 0.1" adds a made-up fading of 0.1 mag over 2018 to 2024 to each control star; "--ours" is the test, run once.
import csv,pathlib,runpy,sys,io,contextlib,collections,numpy as np
D=pathlib.Path(__file__).parent; R=D.parents[1]; SID='5683319842414951936'; av=sys.argv; sys.argv=['x']
with contextlib.redirect_stdout(io.StringIO()): Q=runpy.run_path(str(D/'pair-ztf-lists-test.py'),run_name='x')
sys.argv=av; ecl,season,vals,line,load=[Q[k] for k in('ecl','season','vals','line','load')]; L=list(csv.DictReader(open(R/'data/candidates/pair/ztfown/light.csv')))
def right(b,col):
    q=[r for r in L if r['filter']==b]; P=sorted({r['file'] for r in q}); S=sorted({r['star'] for r in q}); M=np.full((len(P),len(S)),np.nan); E=M.copy(); t=np.zeros(len(P)); ip={p:i for i,p in enumerate(P)}; js={s:i for i,s in enumerate(S)}; c=np.zeros(len(S)); g=np.zeros(len(S))
    for r in q: i,j=ip[r['file']],js[r['star']]; M[i,j]=float(r[col]); E[i,j]=float(r['err']); t[i]=float(r['mjd']); c[j]=float(r['colour']); g[j]=float(r['g'])
    me=js[SID]; use=(np.isfinite(M).mean(0)>.6)&(np.arange(len(S))!=me); c-=c[me]; off=np.nanmedian(M[:,use]-np.nanmedian(M[:,use],0),1); k=np.zeros(len(P)); star=None
    for _ in range(12):
        z=M-off[:,None]-k[:,None]*c; star=np.nanmedian(z,0)
        for i in range(len(P)):
            f=use&np.isfinite(M[i]); y=M[i,f]-star[f]; A=np.c_[np.ones(f.sum()),c[f]]; w=w0=1/np.hypot(E[i,f],.01)
            for _ in range(6): s=np.linalg.lstsq(A*w[:,None],y*w,rcond=None)[0]; h=abs(y-A@s)*w0; w=w0*np.sqrt(np.minimum(1,1.5/np.maximum(h,1e-9)))
            off[i],k[i]=s
        k-=np.median(k)
    n=(use&np.isfinite(M)).sum(1); W=M-off[:,None]-k[:,None]*c; W[n<12]=np.nan; ctrl=[j for j in np.flatnonzero(use) if 16.3<g[j]<17.3]; return P,t,W,me,ctrl,int(use.sum()),n
def clip(t,y):
    y=y.copy(); s=season(t); out=0
    for u in np.unique(s):
        k=(s==u)&np.isfinite(y)
        if k.sum()>4: m=np.median(y[k]); e=1.4826*np.median(abs(y[k]-m)); b=k&(abs(y-m)>5*e); out+=int(b.sum()); y[b]=np.nan
    return y,out
def fade(t,y,lo=2018,hi=2024):
    v=vals(t,y); d={k:a[0] for k,a in v.items() if lo<=k<=hi}
    if len(d)<6 or lo not in d or hi not in d: return None
    s,e=line(d); return s*(hi-lo),e*(hi-lo),v
def study(col,ours,plant=0,show=True):
    ans={}
    for b in('zg','zr'):
        P,t,W,me,ctrl,ns,n=right(b,col); C=[]
        for j in ctrl:
            y,_=clip(t,W[:,j]+plant*(t-58513)/365.25/6); f=fade(t,y)
            if f: C.append(f)
        k=np.array([c[0] for c in C]); sp=1.4826*np.median(abs(k-np.median(k)))
        if show: print(f'## {b} {col}: pictures {len(t)}, with 12 or more stars {int((n>=12).sum())}, setting stars {ns}, control stars {len(C)}; their change 2018 to 2024: middle {np.median(k):+.3f} spread {sp:.3f} largest {np.sort(abs(k))[::-1][:4].round(3)}'); 
        if plant: print('   planted',plant,'found above 5 errors:',sum(c[0]>5*max(c[1],sp) for c in C),'of',len(C))
        if ours:
            o=~ecl(t); y,cut=clip(t[o],W[o,me]); d,e,v=fade(t[o],y); e=max(e,sp); tt,MM=load(b); q=MM[:,1:]-np.nanmedian(MM[:,1:],0); cat=MM[:,0]-np.nanmedian(q,1); near=[int(np.argmin(abs(tt-x))) for x in t[o]]; cy=np.array([cat[i] if abs(tt[i]-x)<.001 else np.nan for i,x in zip(near,t[o])]); f=fade(t[o],y-cy); dd,de=f[0],f[1]; j=v[2025][0]-v[2024][0]; cc=[c[2][2025][0]-c[2][2024][0] for c in C if 2025 in c[2]]; je=max(np.hypot(v[2025][1],v[2024][1]),1.4826*np.median(abs(np.array(cc)-np.median(cc))))
            print('   season values',{a:(round(float(x[0]-v[2018][0]),3),round(float(x[1]),3),x[2]) for a,x in v.items()},'points cut',cut); print(f'   OWN fading 2018 to 2024: {d:.3f} +- {e:.3f} ({d/e:.1f} errors); own minus catalogue, same nights: {dd:+.3f} +- {de:.3f}; control stars as large {np.mean(abs(k)>=d):.2f}; 2025 minus 2024: {j:+.3f} +- {je:.3f}'); ans[b]=(d,e,dd,de,j,je)
    if ours:
        A=list(ans.values()); r='NOT MADE BY THE CATALOGUE PROGRAM' if all(a[0]>5*a[1] and abs(a[2])<3*a[3] and abs(a[2])<.03 for a in A) else 'PARTLY MADE BY IT' if any(abs(a[2])>3*a[3] and abs(a[2])>.03 for a in A) else 'OPEN'
        w=np.array([1/a[5]**2 for a in A]); m=sum(w*np.array([a[4] for a in A]))/w.sum(); e=max(w.sum()**-.5,.0141); print('QUESTION 1:',r); print(f'QUESTION 2: {m:+.3f} +- {e:.3f}',"GOES ON" if m>3*e else "TURNS" if m<-3*e else "NEITHER SHOWN"); return r
if __name__=='__main__':
    if '--ours' in sys.argv: a=study('m15',True); print('\nlarger circle'); b=study('m25',True); print('\nANSWER 1:',a if a==b else 'OPEN (the larger circle says otherwise)')
    else: study('m15',False,float(sys.argv[2]) if '--plant' in sys.argv else 0)
