# ZTF changed how its camera chips are read out on 22/23 October 2019 (MJD 58779; ZTF supplement 5.0 and release notes, note 17; Zubercal overview, 2.6). Is the fading there in the nights after it alone? Season values were known, so a check, not a blind test.
import pathlib,runpy,sys,io,contextlib,numpy as np
D=pathlib.Path(__file__).parent; sys.argv=['x']
with contextlib.redirect_stdout(io.StringIO()): Q=runpy.run_path(str(D/'pair-ztf-own-test.py'),run_name='x')
ecl,season,load,right,clip=[Q[k] for k in('ecl','season','load','right','clip')]; CH=58779
def rate(t,y,step=False,lo=CH,hi=60888):
    k=np.isfinite(y)&(t>=lo)&(t<hi); t,y=t[k],y[k]; s=season(t); U=[u for u in np.unique(s) if (s==u).sum()>=3]; k=np.isin(s,U); t,y,s=t[k],y[k],s[k]
    def f(m):
        w=np.array([1/((s[m]==u).sum())**.5 for u in s[m]]); A=np.c_[np.ones(m.sum()),(t[m]-58500)/365.25/6]; A=np.c_[A,t[m]>CH] if step else A
        return np.linalg.lstsq(A*w[:,None],y[m]*w,rcond=None)[0][1:]
    a=f(s>0); J=np.array([f(s!=u) for u in U]); n=len(U); return a,np.sqrt((n-1)/n*((J-J.mean(0))**2).sum(0)),len(t),U
for b in('zr','zg'):
    P,t,W,me,ctrl,ns,n=right(b,'m15'); tt,MM=load(b); q=MM[:,1:]-np.nanmedian(MM[:,1:],0); z=np.nanmedian(q,1)
    for name,T,our,stars in(('own',t,W[:,me],[W[:,j] for j in ctrl]),('lists',tt,MM[:,0]-z,[MM[:,j]-z for j in range(1,MM.shape[1])])):
        o=~ecl(T); y=clip(T[o],our[o])[0]; C=[clip(T,c)[0] for c in stars]
        a,e,m,U=rate(T[o],y); c=np.array([rate(T,x)[0][0] for x in C]); sp=1.4826*np.median(abs(c-np.median(c))); E=max(e[0],sp)
        print(f'{b} {name}: nights after the change only, seasons {int(min(U))} to {int(max(U))}, {m} nights: {a[0]:+.3f} +- {E:.3f} per six years ({a[0]/E:.1f} errors); comparison stars middle {np.median(c):+.3f} spread {sp:.3f}, as much {int((c>=a[0]).sum())} of {len(c)}')
        a,e,m,U=rate(T[o],y,True,58331); c=np.array([rate(T,x,True,58331)[0][1] for x in C]); sp=1.4826*np.median(abs(c-np.median(c))); print(f'     line and a step at the change together: line {a[0]:+.3f} +- {e[0]:.3f}, step {a[1]:+.3f} +- {max(e[1],sp):.3f} ({a[1]/max(e[1],sp):.1f} errors); step of comparison stars middle {np.median(c):+.3f} spread {sp:.3f}')
