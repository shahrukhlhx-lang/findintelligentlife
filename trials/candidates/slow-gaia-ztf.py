# Gaia G of star A (kept file) against ZTF red: Gaia points and ZTF nights within 3 days at the same phase are too few, so ZTF is modelled per 100 days (level + wave of 2.7097 d) and read at the moments of Gaia
import runpy,pathlib,pickle,sys,numpy as np
D=pathlib.Path(__file__).resolve().parent; T=runpy.run_path(str(D/'slow-trend.py'),run_name='x'); X,season,S,H,N=T['X'],T['season'],T['S'],T['H'],T['N']; P=2.7097
d=pickle.load(open(N['ROOT']/'data/random/follow-up/look2_EpochPhotometry.pkl','rb')); f=np.array(d['g_flux'],float); k=np.isfinite(f); t=np.array(d['g_obs_time'],float)[k]+55197; m=-2.5*np.log10(f[k]); e=1.0857*np.array(d['g_flux_error'],float)[k]/f[k]; o=np.argsort(t); t,m,e=t[o],m[o],e[o]
print('Gaia points',len(t),'from',t[0],'to',t[-1],'error',np.median(e)); s=season(t); print('by season (from May), nights as one value:')
n=np.floor(t/1.0).astype(int); u=np.unique(n); v=np.array([np.median(m[n==i]) for i in u]); su=season(u); M=np.median(v)
for y in np.unique(su): q=v[su==y]; print(y,len(q),(np.median(q)-M).round(4),'+-',(1.2533*q.std()/len(q)**.5).round(4))
for o in('653213100001822','654216200001780'):
    z=X[o]; R=[]
    for a,b in zip(t,m):
        w=abs(z[:,1]-a)<50
        if len(set(np.floor(z[w,1])))<12: continue
        x=2*np.pi*z[w,1]/P; A=np.c_[np.ones(w.sum()),np.cos(x),np.sin(x),(z[w,1]-a)/50]; c,*_=np.linalg.lstsq(A,z[w,2],rcond=None); r=z[w,2]-A@c; g=abs(r)<.08; c,*_=np.linalg.lstsq(A[g],z[w,2][g],rcond=None); R.append((a,b,c[0],c[0]+c[1]*np.cos(2*np.pi*a/P)+c[2]*np.sin(2*np.pi*a/P)))
    R=np.array(R); 
    for j,nm in((2,'level only'),(3,'level and wave')): print(o,nm,len(R),'Gaia-ZTF scatter',np.std(R[:,1]-R[:,j]).round(4),'slope Gaia on ZTF',np.round(np.polyfit(R[:,j],R[:,1],1)[0],2),'corr',np.corrcoef(R[:,j],R[:,1])[0,1].round(2))
    for lo,hi in((58200,58450),(58450,58700),(58700,58900)): q=(R[:,0]>lo)&(R[:,0]<hi); print('  ',lo,hi,q.sum(),'Gaia-ZTF',(np.median(R[q,1]-R[q,3])).round(3),'Gaia',(np.median(R[q,1])-M).round(3),'ZTF',np.median(R[q,3]).round(3)) if q.sum() else None
print('\nADDED control: the same with 400 wrong periods between 1.3 and 8 days (scatter Gaia minus ZTF, how many as small)')
z=np.vstack([X['653213100001822'],X['654216200001780']-np.array([0,0,.016]+[0]*8)])
def sc(P):
    R=[]
    for a,b in zip(t,m):
        w=abs(z[:,1]-a)<50
        if w.sum()<20: continue
        x=2*np.pi*z[w,1]/P; A=np.c_[np.ones(w.sum()),np.cos(x),np.sin(x),(z[w,1]-a)/50]; c,*_=np.linalg.lstsq(A,z[w,2],rcond=None); r=z[w,2]-A@c; g=abs(r)<.08; c,*_=np.linalg.lstsq(A[g],z[w,2][g],rcond=None); R.append(b-c[0]-c[1]*np.cos(2*np.pi*a/P)-c[2]*np.sin(2*np.pi*a/P))
    return np.std(R),len(R)
b=sc(P); q=np.array([sc(p)[0] for p in 1/np.random.default_rng(1).uniform(1/8,1/1.3,400)]); print('2.7097 d:',b,'wrong periods: middle',np.median(q).round(4),'smallest',np.sort(q)[:4].round(4),'as small',(q<=b[0]).sum())
f=1/np.linspace(1/8,1/1.3,3000); q=np.array([sc(p)[0] for p in f]); i=np.argsort(q)[:8]; print('best periods',f[i].round(4),q[i].round(4))
