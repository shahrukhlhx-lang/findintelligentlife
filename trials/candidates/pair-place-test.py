# Plan: pair-place-plan.md. Without words: trial on comparison stars, our star is not read out. "--ours": the test, run once.
import csv,pathlib,runpy,sys,io,contextlib,numpy as np
from scipy.optimize import linear_sum_assignment as H
D=pathlib.Path(__file__).parent; av=sys.argv; sys.argv=['x']
with contextlib.redirect_stdout(io.StringIO()): Q=runpy.run_path(str(D/'pair-ztf-own-test.py'),run_name='x')
sys.argv=av; ecl,season,load,right,clip=[Q[k] for k in('ecl','season','load','right','clip')]; PER=6.92996; FULL={'zr':.104,'zg':.130}; rng=np.random.default_rng(20270102)
PL={(r['band'],r['picture']):r for r in csv.DictReader(open(D.parents[1]/'data/candidates/pair/places.csv'))}
def pairs(t,A,phase,far=40):
    s=season(t); o=~ecl(t)&np.isfinite(A[:,0]); e=np.where(o&(s>=2018)&(s<=2020))[0]; l=np.where(o&(s>=2022)&(s<=2024))[0]; f=lambda i:abs(A[e][:,None,i]-A[l][:,i]); d=np.hypot(f(3),f(4))
    M=(d<=far)&(f(0)<.7)&(f(1)<.2)&(f(2)<.3)
    if phase: M&=abs(((t[e][:,None]-t[l])/PER+.5)%1-.5)<.12
    i,j=H(np.where(M,d,1e4)); k=M[i,j]; return e[i[k]],l[j[k]]
def val(t,y,e,l):
    m=y[l]-y[e]; d=(t[l]-t[e])/365.25; k=np.isfinite(m); m,d=m[k],d[k]; n=len(m)
    if n<5: return np.nan,np.nan,n
    B=rng.integers(0,n,(1000,n)); return m.sum()/d.sum()*6,(m[B].sum(1)/d[B].sum(1)).std()*6,n
OUT={}
for b in('zr','zg'):
    P,t,W,me,ctrl,ns,n=right(b,'m15'); A=np.array([[float(PL[b,p][k]) for k in('seeing','airmass','logsky','x','y')] for p in P]); s=season(t)
    assert np.allclose(t,[float(PL[b,p]['mjd']) for p in P],atol=.01)
    tt,MM=load(b); q=MM[:,1:]-np.nanmedian(MM[:,1:],0); z=np.nanmedian(q,1); ix=np.array([np.argmin(abs(tt-x)) for x in t]); good=abs(tt[ix]-t)<.001
    SRC={'own':([W[:,j] for j in ctrl],lambda:W[:,me]),'lists':([np.where(good,(MM[:,j]-z)[ix],np.nan) for j in range(1,MM.shape[1])],lambda:np.where(good,(MM[:,0]-z)[ix],np.nan))}
    print('\n##',b)
    for way,ph,far in(('A no phase',0,40),('B phase',1,40),('A, 20 px',0,20)):
        e,l=pairs(t,A,ph,far); dt=(t[l]-t[e])/365.25; print(f' {way}: pairs {len(e)}, years between {dt.mean():.1f} ({dt.min():.1f} to {dt.max():.1f}), late minus early x {(A[l,3]-A[e,3]).mean():+.0f} y {(A[l,4]-A[e,4]).mean():+.0f} px; early seasons {dict(zip(*[v.tolist() for v in np.unique(s[e],return_counts=True)]))} late {dict(zip(*[v.tolist() for v in np.unique(s[l],return_counts=True)]))}')
        for name,(stars,our) in SRC.items():
            C=[clip(t,y)[0] for y in stars]; c=np.array([val(t,y,e,l)[0] for y in C]); c=c[np.isfinite(c)]; sp=1.4826*np.median(abs(c-np.median(c))); hit={}
            for plant in(0,.1):
                R=[]
                for _ in range(200):
                    y=C[rng.integers(len(C))]; y=y+plant*(t-58500)/365.25/6+np.where(s<2022,.01,.03)*np.sin(2*np.pi*(t/PER+rng.random())); v,er,nn=val(t,y,e,l); R.append((v,max(er,sp)))
                R=np.array(R); R=R[np.isfinite(R[:,0])]; hit[plant]=(R[:,0]>3*R[:,1]).mean(); mid=np.median(R[:,0]); se=np.median(R[:,1]); print(f'    {name}: added {plant}: found middle {mid:+.3f}, scatter {R[:,0].std():.3f}, usual error {se:.3f}, above 3 errors {100*hit[plant]:.0f}%')
            print(f'    {name}: comparison stars {len(c)} unchanged: middle {np.median(c):+.3f} spread {sp:.3f} largest {np.sort(abs(c))[::-1][:4].round(3)}; ENOUGH POWER: {hit[.1]>=.8 and hit[0]<=.05}'); OUT[b,way,name]=hit[.1],hit[0],len(e)
            if '--ours' in sys.argv:
                v,er,nn=val(t,clip(t,np.where(ecl(t),np.nan,our()))[0],e,l); E=max(er,sp); F=FULL[b]; en=hit[.1]>=.8 and hit[0]<=.05 and nn>=10; a='INCONCLUSIVE' if not en else 'SURVIVES' if v>3*E and v>=F/2 and abs(v-F)<3*E else 'FALLS AWAY' if v+2*E<F/2 else 'INCONCLUSIVE'
                print(f'    OURS {name}: {v:+.3f} +- {E:.3f} per six years ({v/E:.1f} errors), pairs {nn}, full value {F}; comparison stars as much {int((abs(c)>=v).sum())} of {len(c)} -> {a}')
