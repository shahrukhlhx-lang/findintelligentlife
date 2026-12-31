# ADDED after the waves were seen: colour of the turning wave. Pairs of green and red points of one night less than 0.02 P apart, season middles taken off; slope of green on red with equal errors; whole nights drawn again
import runpy,pathlib,numpy as np
D=pathlib.Path(__file__).resolve().parent; T=runpy.run_path(str(D/'slow-trend.py'),run_name='x'); X,season,S=T['X'],T['season'],T['S']; rng=np.random.default_rng(4)
def lev(v,Y=None): s=season(v[:,1]); return v[:,2]-np.array([np.median(v[s==i,2]) for i in s])
def tls(x,y,er=1.): sx,sy,sxy=np.var(x),np.var(y),np.cov(x,y)[0,1]; l=er; return (sy-l*sx+np.sqrt((sy-l*sx)**2+4*l*sxy**2))/(2*sxy)
for s,g,r in(('A','653113100001100','653213100001822'),('A','654116200001114','654216200001780'),('B','345102100003767','345202100008236')):
    P=S[s]['P']; G,R=X[g],X[r]; yg,yr=lev(G),lev(R); w=2*np.pi/P
    # wave with one size ratio k and shared shape: per season c,s in red, k times that in green
    def ks(gi,ri):
        num=den=0; 
        for u in np.unique(season(R[:,1])):
            a=gi[season(G[gi,1])==u]; b=ri[season(R[ri,1])==u]
            if len(a)<20 or len(b)<20: continue
            f=lambda t,y:np.linalg.lstsq(np.c_[np.ones(len(t)),np.cos(w*t),np.sin(w*t)],y,rcond=None); cg=f(G[a,0]-2458000,yg[a])[0][1:]; cr=f(R[b,0]-2458000,yr[b])[0][1:]; num+=cg@cr; den+=(cr@cr); G2.append(cg@cg)
        return num/den,np.sqrt(sum(G2)/den)
    ga,ra=np.arange(len(G))[abs(yg)<.2],np.arange(len(R))[abs(yr)<.2]; G2=[]; k0=ks(ga,ra); ng,nr=np.floor(G[ga,1]),np.floor(R[ra,1]); bs=[]
    for _ in range(300):
        G2=[]; pick=lambda i,n:np.concatenate([i[n==q] for q in rng.choice(np.unique(n),len(np.unique(n)))]); bs.append(ks(pick(ga,ng),pick(ra,nr)))
    print(s,g,'wave green/red by projection',round(k0[0],2),'and by size',round(k0[1],2),'+-',np.std(bs,0).round(2))
    j=[(i,int(np.argmin(abs(R[:,1]-G[i,1])))) for i in ga]; j=[(a,b) for a,b in j if abs(R[b,1]-G[a,1])<min(.02*P,.05) and abs(yr[b])<.2]; j=np.array(j)
    if len(j)>20: x,y=yr[j[:,1]],yg[j[:,0]]; b=[tls(x[q],y[q]) for q in (rng.integers(0,len(x),len(x)) for _ in range(500))]; print('   same-moment pairs',len(j),'green on red',round(tls(x,y),2),'+-',np.std(b).round(2),'corr',np.corrcoef(x,y)[0,1].round(2))
