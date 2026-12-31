# star 3 of look 2: 29 velocities of Gaia DR4: circular orbit fitted at 300,000 trial periods 0.3 to 300 days; chance by 1,000 shuffles (coarser grid); ZTF and Gaia light at the same periods
import runpy,pathlib,numpy as np,pickle,csv
G=runpy.run_path(str(pathlib.Path(__file__).with_name('follow-up-gaia-store.py'))); H=G['N']['H']; S=G['S']; import pyarrow.parquet as pq
r=G['find']('Spectroscopy/RvsTwoBodyOrbit',S['look2']); t=r[1].read().to_pydict() if r else None; k=[i for i,s in enumerate(t['source_id']) if s==S['look2']] if t else []; __name__=='__main__' and print('Gaia orbit table:',[{c:v[i] for c,v in t.items()} for i in k] or 'none')
d=pickle.load(open(H/'look2_RvsEpochParametersSingle.pkl','rb')); T=np.array(d['obs_time_rv'],float); v=np.array(d['radial_velocity'],float); e=np.array(d['radial_velocity_error'],float)
g=np.isfinite(T+v+e); T,v,e=T[g],v[g],e[g]; e=np.hypot(e,2); o=np.argsort(T); T,v,e=T[o],v[o],e[o]
if __name__=='__main__':
    for a in zip(T.round(3),v.round(1),e.round(1)): print(*a,end=' | ')
    print('\nn',len(T),'span',np.ptp(T),'chi2 constant',(((v-np.average(v,weights=e**-2))/e)**2).sum())
def gls(t,y,e,f,Y=None): # chi2 of the constant fit minus chi2 of sine+constant, for many frequencies; Y: matrix of shuffled values
    w=e**-2; w=w/w.sum(); y=np.atleast_2d(y if Y is None else Y); out=np.empty((len(f),len(y))); ym=y-(y*w).sum(1,keepdims=True)
    for a in range(0,len(f),20000):
        x=2*np.pi*np.outer(f[a:a+20000],t); c,s=np.cos(x),np.sin(x); c-=(c*w).sum(1,keepdims=True); s-=(s*w).sum(1,keepdims=True)
        cc,ss,cs=(w*c*c).sum(1),(w*s*s).sum(1),(w*c*s).sum(1); yc=(c*w)@ym.T; ys=(s*w)@ym.T; D=(cc*ss-cs**2)[:,None]; out[a:a+20000]=(ss[:,None]*yc**2+cc[:,None]*ys**2-2*cs[:,None]*yc*ys)/D
    return out/(w*ym**2).sum(1)
if __name__=='__main__':
    f=np.arange(1/300,1/.3,1/(np.ptp(T)*8)); p=gls(T,v,e,f)[:,0]; o=np.argsort(-p); seen=[]
    for i in o:
        if all(abs(f[i]-x)>3/np.ptp(T) for x in seen): seen.append(f[i]); print(f'period {1/f[i]:.5f} d, share explained {p[i]:.4f}')
        if len(seen)>7: break
    rng=np.random.default_rng(2); sh=np.array([rng.permutation(len(v)) for _ in range(1000)]); m=np.zeros(1000)
    for q in range(0,1000,100):
        ii=sh[q:q+100]; m[q:q+100]=gls(T,None,e,f[::2],Y=v[ii]).max(0)
    print('frequencies',len(f),'shuffles as strong',(m>=p.max()).sum(),'of 1000; strongest shuffle',m.max())
    def fit(P,h=1):
        A=np.c_[np.ones(len(T)),*[z(2*np.pi*T*j/P) for j in range(1,h+1) for z in (np.sin,np.cos)]]; c,*_=np.linalg.lstsq(A/e[:,None],v/e,rcond=None); q=v-A@c; return c,(q/e)**2
    for P in (1/f[p.argmax()],2.7097,5.4194,1.35485):
        b=min(np.linspace(P*(1-3e-4),P*(1+3e-4),2001),key=lambda P:fit(P)[1].sum()); c,x=fit(b); print(f'near {P:.4f}: best {b:.5f} d, half swing {np.hypot(*c[1:]):.1f} km/s, middle {c[0]:.1f}, chi2 {x.sum():.1f} for {len(T)-4}')
