# R3: rhythm in Gaia DR4's G light (113 passes). Added after seeing Gaia's flag VARIABLE. Lomb-Scargle with 0.02 to 12 cycles a day; 1,000 shuffles; the light in BP and RP at the same rhythm; DECam green exposures.
import pickle,pathlib,numpy as np
D=pathlib.Path(__file__).resolve().parents[2]/'data/candidates/red'; d=pickle.load(open(D/'R3_epoch.pkl','rb')); rng=np.random.default_rng(3)
t,y,e=[np.asarray(d[k],float) for k in('g_obs_time','g_flux','g_flux_error')]; m=np.median(y); y=y/m; e=e/m; print('passes',len(t),'days %.0f'%np.ptp(t),'median error %.4f, scatter %.4f, chi2 per point %.1f'%(np.median(e),1.4826*np.median(abs(y-1)),(((y-1)/e)**2).mean()),'lowest %.3f highest %.3f'%(y.min(),y.max()))
s=np.hypot(e,.01); w=1/s**2; fr=np.arange(.02,12,1/np.ptp(t)/5)
E=np.exp(2j*np.pi*np.outer(fr,t-t.mean())); C,S=E.real,E.imag
def gls(y,w,C=C,S=S):
    W=w/w.sum(); Y=y-(W*y).sum(); YY=(W*Y*Y).sum(); c,s_=C@W,S@W; YC,YS=C@(W*Y),S@(W*Y); CC=(C*C)@W-c*c; SS=(S*S)@W-s_*s_; CS=(C*S)@W-c*s_; D_=CC*SS-CS**2; return (SS*YC**2+CC*YS**2-2*CS*YC*YS)/(YY*D_)
p=gls(y,w); o=np.argsort(-p); top=[]
for i in o:
    if all(abs(fr[i]-fr[j])>.01 for j in top): top.append(i)
    if len(top)==8: break
print('strongest rhythms: ',[(round(1/fr[i],5),round(fr[i],4),round(p[i],3)) for i in top])
q=[]
for _ in range(1000): j=rng.permutation(len(y)); q.append(gls(y[j],w[j]).max())
q=np.array(q); print('strongest %.3f; shuffles median %.3f, 99.9%% %.3f, as strong %d of 1000'%(p.max(),np.median(q),np.quantile(q,.999),(q>=p.max()).sum()))
def fit(t,y,w,f,n=1):
    B=np.column_stack([np.ones(len(t))]+[g(2*np.pi*k*f*(t-3000)) for k in range(1,n+1) for g in(np.cos,np.sin)]); A=B*np.sqrt(w)[:,None]; c=np.linalg.lstsq(A,y*np.sqrt(w),rcond=None)[0]; return c,((y-B@c)**2*w).sum(),np.sqrt(np.diag(np.linalg.inv(A.T@A)))
f=fr[top[0]]; g=np.linspace(f-2e-3,f+2e-3,4001); x=[fit(t,y,w,a)[1] for a in g]; f=g[np.argmin(x)]
for n in(1,2,3): c,chi,er=fit(t,y,w,f,n); print(n,'waves: chi2 %.1f for %d'%(chi,len(t)-2*n-1),'half amplitudes',[round(float(np.hypot(c[2*k-1],c[2*k])),4) for k in range(1,n+1)],'+-',round(float(er[1]),4))
c1=fit(t,y,w,f/2,2); print('at the double period: chi2 %.1f'%c1[1],'half amplitudes',np.hypot(c1[0][1::2],c1[0][2::2]).round(4))
c,_,er=fit(t,y,w,f); ph=np.arctan2(c[2],c[1]); print('period %.6f days'%(1/f))
for b in('bp','rp'):
    T,F,Z=[np.asarray(d[f'{b}_{k}'],float) for k in('obs_time','flux','flux_error')]; k=np.isfinite(T+F+Z); T,F,Z=T[k],F[k],Z[k]; M=np.median(F); a,_,u=fit(T,F/M,(M/Z)**2,f); print(b,len(T),'half amplitude %.3f +- %.3f, phase against G %.0f degrees'%(np.hypot(a[1],a[2]),u[1],np.degrees((np.arctan2(a[2],a[1])-ph+np.pi)%(2*np.pi)-np.pi)),'scatter/err %.2f'%np.sqrt(np.mean(((F-M)/Z)**2)))
third=np.array_split(np.argsort(t),3); print('three parts of the time:',[(lambda q:(round(float(np.hypot(q[0][1],q[0][2])),4),round(float(np.degrees(np.arctan2(q[0][2],q[0][1]))))))(fit(t[k],y[k],w[k],f)) for k in third])
np.savetxt(pathlib.Path(__file__).with_name('red-R3-gaia-light.csv'),np.c_[t,y*m,e*m,(t*f)%1],delimiter=',',header='gaia_obs_time,g_flux_e_per_s,error,phase',comments='',fmt='%.6f')
