# Figures 3 and 4 of version 2. 3: change of every one of the 100 comparison stars and of ours (pair-trend.py). 4: ZTF r, ATLAS o, Catalina by season, each on its own level, sizes not rescaled (pair-catch-test.py).
import runpy,pathlib,csv,sys,importlib.util,io,contextlib,json,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
D=pathlib.Path(__file__).resolve().parent; R=D.parents[1]; O=R/'pages/paper'
plt.rcParams.update({'font.size':9,'axes.spines.top':False,'axes.spines.right':False,'font.family':'STIXGeneral','mathtext.fontset':'stix','pdf.fonttype':42})
sys.argv=['x']
with contextlib.redirect_stdout(io.StringIO()): Q=runpy.run_path(str(D/'pair-trend.py'),run_name='x')
X,C,ME,mids,line,ecl,phase=[Q[k] for k in('X','C','ME','mids','line','ecl','phase')]; V={}
for b in 'rg':
    v=X[ME[b]]; o=~ecl(phase(v[:,0])); me=mids(v[o,1],v[o,2]); Y=sorted(me); M=[]
    for c in C:
        k=c['oid_'+b]; m=mids(X[k][:,1],X[k][:,2]) if k in X else {}
        M.append([m[y] for y in Y] if set(me)<=set(m) else [np.nan]*len(Y))
    M=np.array(M); M=M-M.mean(1)[:,None]; E=np.nanmedian(M,0); V[b]=(np.array([line(dict(zip(Y,m-np.nanmedian(np.delete(M,i,0),0))))[0]*7 if np.isfinite(m).all() else np.nan for i,m in enumerate(M)]),line({y:me[y]-E[i] for i,y in enumerate(Y)}))
f,a=plt.subplots(figsize=(3.35,3.1)); r,g=V['r'][0],V['g'][0]; a.axhline(0,c='#bbb',lw=.6); a.axvline(0,c='#bbb',lw=.6)
a.plot(r,g,'o',ms=3.2,mfc='none',mec='#555',mew=.7,label='100 comparison stars'); a.errorbar(V['r'][1][0]*7,V['g'][1][0]*7,V['g'][1][1]*7,V['r'][1][1]*7,fmt='o',c='#c45a00',ms=5.5,lw=1.2,label='this star')
a.set_xlabel('Change in $r$, 2017 to 2024 (mag)'); a.set_ylabel('Change in $g$ (mag; positive = fainter)'); a.legend(frameon=False,fontsize=8,loc='upper left'); a.set_xlim(-.03,.125); a.set_ylim(-.06,.165); plt.tight_layout(); plt.savefig(O/'figure-3.pdf'); plt.savefig(O/'figure-3.png',dpi=200)
print('pairs',int((np.isfinite(r)&np.isfinite(g)).sum()),{b:(round(V[b][1][0]*7,3),round(V[b][1][1]*7,3),round(float(np.nanmax(abs(V[b][0]))),3)) for b in V})
# --- figure 4
sys.argv=['x','--ours']; s=importlib.util.spec_from_file_location('t',D/'pair-catch-test.py'); t=importlib.util.module_from_spec(s); s.loader.exec_module(t)
def curve(a,lo,hi):
    z=t.T(*a); y=np.where(z.ec,np.nan,z.Y[:,0]); F=lambda i:t.full(z.t[i],z.k[i],y[i],lo,hi); allc=[t.full(z.t,z.k,z.Y[:,j],lo,hi) for j in z.cmp]; base=F(np.arange(len(y))); xs=sorted(base); allc=[c for c in allc if c and all(u in c for u in xs)]; K=np.array([[c[u] for u in xs] for c in allc]); K=np.median(K-K.mean(1)[:,None],0)
    ok=np.flatnonzero(np.isfinite(y)); se=t.season(z.t); G={}; [G.setdefault((z.k[i],se[i]),[]).append(i) for i in ok]; B=[]
    for _ in range(300):
        q=F(np.concatenate([np.array(v)[t.rng.integers(0,len(v),len(v))] for v in G.values()]))
        if q and all(u in q for u in xs): w=np.array([q[u] for u in xs]); B.append(w-w.mean())
    o=np.array([base[u] for u in xs])-K; return np.array(xs),o,np.std(B,0),len(allc)
J=json.load(open(R/'data/candidates/pair/trend.json'))['r']; Zx=np.array(J['Y']); Zy=np.array(J['d']); v=X[ME['r']]; o=~ecl(phase(v[:,0])); ss=np.floor((v[o,1]-58331)/365.25).astype(int)+2018; Ze=np.array([1.253*np.std(v[o,2][ss==u],ddof=1)/np.sqrt((ss==u).sum()) for u in Zx])
A=curve((t.A4,'o',2017,2025,2018,2024,(),6),2017,2025); K=curve((['catalina_bigelow'],'',2018,2026,2019,2025,(),5),2018,2026)
f,ax=plt.subplots(3,1,figsize=(3.35,4.9),sharex=True,sharey=True)
for a,(x,y,e,c,m,n,lo) in zip(ax,((Zx,Zy,Ze,'#1f4e79','o','ZTF $r$',2018),(A[0],A[1],A[2],'#c45a00','s','ATLAS $o$, four telescopes',2018),(K[0],K[1],K[2],'#3c7d5a','^','Catalina, no filter',2019))):
    i=(x>=2019)&(x<=2024); y=y-y[i].mean(); a.axhline(0,c='#ccc',lw=.6); a.errorbar(x,y,e,fmt=m,c=c,ms=4,lw=1); i=(x>=lo)&(x<=2024); p=np.polyfit(x[i],y[i],1); a.plot([lo,2024],np.polyval(p,[lo,2024]),c=c,lw=1,alpha=.6); a.set_title(n,loc='left',fontsize=9,pad=2); print(n,dict(zip(x.tolist(),zip(y.round(3).tolist(),e.round(3).tolist()))),'line per 6 yr',round(p[0]*6,3))
ax[0].invert_yaxis(); ax[1].set_ylabel('Change (mag; down = fainter)'); ax[2].set_xlabel('Season (from August of the year)'); ax[2].set_xticks(range(2016,2026)); ax[2].tick_params(axis='x',labelsize=8); plt.tight_layout(h_pad=.4); plt.savefig(O/'figure-4.pdf'); plt.savefig(O/'figure-4.png',dpi=200)
