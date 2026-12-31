# size of the known rhythm per season and colour, against the mean light; whole nights shuffled; one wave and its half
import runpy,pathlib,itertools,json,numpy as np
D=pathlib.Path(__file__).resolve().parent; T=runpy.run_path(str(D/'slow-trend.py'),run_name='x'); X,season,S,H=T['X'],T['season'],T['S'],T['H']; rng=np.random.default_rng(5); C=T['C']
def fit(t,y,P):
    x=2*np.pi*(t-58000)/P; A=np.c_[np.ones(len(t)),np.cos(x),np.sin(x),np.cos(2*x),np.sin(2*x)]; c,*_=np.linalg.lstsq(A,y,rcond=None); r=y-A@c; V=np.linalg.inv(A.T@A)*(r@r)/(len(t)-5); g=np.linspace(0,2*np.pi,100); m=np.c_[np.cos(g),np.sin(g),np.cos(2*g),np.sin(2*g)]@c[1:]; a=np.hypot(c[1],c[2]); return a,((c[1]**2*V[1,1]+c[2]**2*V[2,2])/a**2)**.5,np.hypot(c[3],c[4]),np.ptp(m),(np.arctan2(c[2],c[1])/2/np.pi)%1,1-(r@r)/((y-y.mean())**2).sum(),c[0]
def season_wave(o,P,n=300):
    v=X[o]; t,y=v[:,0]-2400000.5,v[:,2]; s=season(v[:,1]); R=[]
    for u in np.unique(s):
        k=s==u; q=np.floor(v[k,1]).astype(int); 
        if len(set(q))<12: continue
        a=t[k]; b=y[k]; m=np.median(b); g=abs(b-m)<.2; a,b,q=a[g],b[g],q[g]; b=b-np.polyval(np.polyfit(a-a.mean(),b,2),a-a.mean()); f=fit(a,b,P); nn=np.unique(q); h=0
        for _ in range(n): # whole nights: each night keeps its values and gets the clock time of another night
            p=dict(zip(nn,rng.permutation(nn))); h+=fit(a-q+np.array([p[z] for z in q]),b,P)[5]>=f[5]
        R.append((int(u),int(g.sum()),len(nn),*[round(float(z),4) for z in f[:6]],h/n,float(m)))
    return R
def rank(x): return np.argsort(np.argsort(x))
def spear(x,y): r=lambda a,b:np.corrcoef(rank(a),rank(b))[0,1]; z=r(x,y); n=len(x); pp=[r(x,np.array(p)) for p in (itertools.permutations(y) if n<8 else (rng.permutation(y) for _ in range(20000)))]; return z,np.mean(np.abs(pp)>=abs(z)-1e-9)
if __name__=='__main__':
    tr=json.load(open(H/'trend.json')); out={}
    for s,o in dict.fromkeys([(c['star'],c[k]) for c in C for k in('of_g','of_r')]+[('A','653313100002302')]):
        P=S[s]['P']; R=season_wave(o,P); out[o]=R; b={'1':'g','2':'r','3':'i'}[o[-12] if len(o)==15 else '1']; print('\n##',s,o,'P',P,'\nseason points nights half-swing err half2 full-swing phase explained chance middle')
        [print(*r[:-1],round(r[-1],3)) for r in R]; d=next((v for k,v in tr.items() if o in k),None)
        if d: M=dict(zip(map(int,d['Y']),d['d'])); q=[(M[r[0]],r[6],r[3]) for r in R if r[0] in M]; print('size (full, half-swing) against mean light: rank correlation, chance',*[tuple(np.round(spear(*np.array(q).T[[0,j]]),3)) for j in(1,2)],'(plus = larger when fainter)')
    json.dump(out,open(H/'wave.json','w'))
