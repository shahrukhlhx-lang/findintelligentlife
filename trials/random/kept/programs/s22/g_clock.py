# g_clock.py : the six clocks again: errors not smaller than the median error (one lucky small error must not steer), 1000 shuffles over all periods (seed 22), period uncertainty (1000 redraws), and the twin pair
import numpy as np,csv,pathlib; from astropy.timeseries import LombScargle
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
H=pathlib.Path(__file__).parent; rng=np.random.default_rng(22); z=np.load(H/'lc.npz'); T=list(csv.DictReader(open(H/'table.csv'))); n=len(T)
def lc(i):
    k=z['sid']==i; t,f,e=[z[q][k].astype(float) for q in 'tfe']; o=np.argsort(t); t,f,e=t[o],f[o],e[o]; m=np.median(f); f,e=f/m,e/m; g=(abs(f-1)<8*max(1.4826*np.median(abs(f-1)),np.median(e)))&(e<4*np.median(e)); return t[g],f[g],np.maximum(e[g],np.median(e[g]))
T.sort(key=lambda r:float(r['fap']))
for r in T[:6]:
    t,f,e=lc(int(r['id'])); fr=np.arange(.001,20,1/(np.ptp(t))/4); s=lambda y,w:LombScargle(t,y,w).power(fr,method='fast',assume_regular_frequency=True); p=s(f,e); j=p.argmax(); P=1/fr[j]
    mx=[]
    for _ in range(1000): q=rng.permutation(len(t)); mx.append(s(f[q],e[q]).max())
    mx=np.array(mx); from scipy.stats import gumbel_r; a,b=gumbel_r.fit(mx); ff=np.linspace(fr[j]-2/np.ptp(t),fr[j]+2/np.ptp(t),2001); pp=[]
    for _ in range(300): q=rng.integers(0,len(t),len(t)); pp.append(1/ff[LombScargle(t[q],f[q],e[q]).power(ff).argmax()])
    A=np.vstack([np.ones(len(t)),np.cos(2*np.pi*t/P),np.sin(2*np.pi*t/P)]).T; c=np.linalg.lstsq(A,f,rcond=None)[0]; res=f-A@c; half=[LombScargle(t[h],f[h],e[h]).power(1/P) for h in (t<np.median(t),t>=np.median(t))]
    print(r['id'],r['ra'],r['dec'],'G',r['G'],f'n={len(t)} period {P:.6g} +- {np.std(pp):.2g} d, power {p[j]:.3f}, shuffles as high {(mx>=p[j]).sum()}/1000, chance from curve through shuffles {gumbel_r.sf(p[j],a,b):.1e}, times {n} stars {n*gumbel_r.sf(p[j],a,b):.1e}; half swing {100*np.hypot(c[1],c[2]):.2f}% rest {100*res.std():.2f}%; power in halves {half[0]:.2f} {half[1]:.2f}; next periods',[round(1/fr[k],4) for k in np.argsort(-p)[:400:80]],flush=True)
a,b=3731587296093516800,3731598634807025792; fig,ax=plt.subplots(2,1,figsize=(12,7))
for x,i in zip(ax,(a,b)): t,f,e=lc(i); x.errorbar(t,f,e,fmt='k.'); x.set_title(f'twin candidate Gaia DR4 {i}'); x.set_xlabel('DR4 time, days'); x.set_ylabel('G flux / median')
plt.tight_layout(); plt.savefig(H/'pic_twins.png',dpi=55); print([(r['ra'],r['dec'],r['G']) for r in T if r['id'] in (str(a),str(b))])
