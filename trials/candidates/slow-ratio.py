# colour of the slow change: ratio green/red, i/red, W1/red by a line with errors in both (York by minimising chi square), same seasons only
import runpy,pathlib,json,csv,numpy as np,sys
from scipy.optimize import minimize_scalar
D=pathlib.Path(__file__).resolve().parent; T=runpy.run_path(str(D/'slow-trend.py'),run_name='x'); H=T['H']; tr=json.load(open(H/'trend.json')); neo=json.load(open(H/'neo.json')); rng=np.random.default_rng(2)
def ratio(x,ex,y,ey):
    def chi(k): w=1/(ey**2+k**2*ex**2); a=(w*(y-k*x)).sum()/w.sum(); return (w*(y-k*x-a)**2).sum()
    g=np.linspace(-3,5,3201); c=np.array([chi(k) for k in g]); i=c.argmin(); s=max(1,(c[i]/(len(x)-2)))**.5; k=g[c<=c[i]+s*s]; return g[i],(k.max()-k.min())/2,c[i]/(len(x)-2)
def add(s,b):
    L=[v for k,v in tr.items() if k[0]==s and k[-1]==b]; Y=np.array(L[0]['Y']); d=[np.array(v['d'])-np.mean(v['d']) for v in L]; e=np.array([np.hypot(v['e'],.004) for v in L]); return Y,np.mean(d,0),np.sqrt((e**2).mean(0)/len(L)**.5)
for s in 'AB':
    if not any(k[0]==s for k in tr): continue
    Y,g,eg=add(s,'g'); Y2,r,er=add(s,'r'); k=[i for i,y in enumerate(Y) if y in Y2]; j=[list(Y2).index(Y[i]) for i in k]; print('\n##',s,'seasons',Y.tolist(),'g',g.round(3).tolist(),'r',r.round(3).tolist())
    print(' g/r: ratio, error, chi2/dof',np.round(ratio(r[j],er[j],g[k],eg[k]),3),'without the last season',np.round(ratio(r[j][:-1],er[j][:-1],g[k][:-1],eg[k][:-1]),3))
    for b in ('W1','W2'):
        n=neo[s+b]; t=np.array(n['t']); d=np.array(n['d']); e=np.array(n['e']); q=np.floor((t-58239)/365.25)+2018; X=[];
        for y in Y2:
            m=(q==y)&np.isfinite(d)
            if m.any(): X.append((y,np.average(d[m],weights=e[m]**-2.),(e[m]**-2.).sum()**-.5))
        X=np.array(X); jj=[list(Y2).index(y) for y in X[:,0]]; print(f' {b}/r:',np.round(ratio(r[jj],er[jj],X[:,1],X[:,2]),3),X.round(3).tolist())
