# ADDED after the result (31 December 2026): can the wave with the orbit, sampled on few nights, fake or change the slow fading? Season level alone against season level + wave of that season, fitted together.
import runpy,pathlib,numpy as np
D=pathlib.Path(__file__).parent; Q=runpy.run_path(str(D/'pair-depth.py'),run_name='x'); B,phase,ecl,season=[Q[k] for k in('B','phase','ecl','season')]
def line(Y,d,e):
    Y=np.array(Y,float); d=np.array(d); p=np.polyfit(Y,d,1); r=d-np.polyval(p,Y); s=np.sqrt((r**2).sum()/(len(Y)-2)/((Y-Y.mean())**2).sum()); j=max(abs(np.polyfit(np.delete(Y,i),np.delete(d,i),1)[0]-p[0]) for i in range(len(Y))); return p[0]*(Y[-1]-Y[0]),max(s,j)*(Y[-1]-Y[0])
for b in 'gr':
    v=B[b]; ph=phase(v[:,0]); o=~ecl(ph); v,ph=v[o],ph[o]; s=season(v[:,1]) if np.ndim(season(v[:,1])) else np.array([season(x) for x in v[:,1]]); out=[]
    for y in np.unique(s):
        k=s==y; n=len(set(np.floor(v[k,1]))); 
        if n<9: print(b,int(y),'nights',n,'too few for a wave, left out'); continue
        w=1/np.hypot(v[k,3],.01); A=np.c_[np.ones(k.sum()),np.cos(2*np.pi*ph[k]),np.sin(2*np.pi*ph[k])]; c=np.linalg.lstsq(A*w[:,None],v[k,2]*w,rcond=None)[0]; m=float((v[k,2]*w**2).sum()/(w**2).sum()); out.append((int(y),m,c[0],float(np.hypot(c[1],c[2])),n))
    Y=[x[0] for x in out]; a=line(Y,[x[1] for x in out],0); c=line(Y,[x[2] for x in out],0)
    print(b,'seasons',Y,'\n level alone',[round(x[1],3) for x in out],'\n with wave  ',[round(float(x[2]),3) for x in out],'\n half swing ',[round(x[3],3) for x in out],'nights',[x[4] for x in out]); print(f' fading {Y[0]} to {Y[-1]}: level alone {a[0]:.3f} +- {a[1]:.3f}; with wave {c[0]:.3f} +- {c[1]:.3f}')
