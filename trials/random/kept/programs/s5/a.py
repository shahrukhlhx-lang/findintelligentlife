import sys; sys.path.insert(0,'random'); from lcs import *; from scipy.spatial import cKDTree; from astropy.timeseries import LombScargle; import pickle
d=load('random/s5/g.csv'); L=lcs(5); ix={s:i for i,s in enumerate(d['source_id'])}; G=d['phot_g_mean_mag']; k=[s for s in L if len(L[s][0])>25]; I=np.array([ix[s] for s in k]); g=G[I]
S=[stat(*L[s]) for s in k]; P={c:np.array([s[c] for s in S]) for c in S[0]}
def run(y,n=60):
    o=np.argsort(g); r=np.empty(len(g))
    for j,q in enumerate(o): w=o[max(0,j-n):j+n+1]; m=np.median(y[w]); r[q]=(y[q]-m)/(1.48*np.median(abs(y[w]-m))+1e-12)
    return r
ex=run(np.log10(P['mad'])); print(len(L),len(k),'variable',(ex>3).sum())
R=[]; fr=np.arange(.02,12,1/2000/6)
for j in np.flatnonzero((ex>2.5)&(g<20)):
    t,f,e=L[k[j]]; y=-2.5*np.log10(f/np.median(f)); q=abs(y-np.median(y))<6*1.48*np.median(abs(y-np.median(y))); t,y,e=t[q],y[q],e[q]/f[q]
    if len(t)<25: continue
    p=LombScargle(t,y,e+.003).power(fr); b=p.argmax(); fine=np.linspace(fr[b]-1e-3,fr[b]+1e-3,4001); pf=LombScargle(t,y,e+.003).power(fine); R.append((pf.max(),1/fine[pf.argmax()],j,len(t),(1-pf.max())**((len(t)-3)/2)*4000))
R.sort(reverse=True); pickle.dump((R,k,I,ex),open('random/s5/r.pkl','wb')); print('searched',len(R))
def pr(j,x=''): i=I[j]; print(k[j],f"{d['ra'][i]:.5f} {d['dec'][i]:+.5f} G{g[j]:.2f} c{d['bp_rp'][i]:.2f} n{P['n'][j]} mad{P['mad'][j]:.4f}({ex[j]:+.1f}) plx{d['parallax'][i]:.2f} ruwe{d['ruwe'][i]:.1f} mp{d['ipd_frac_multi_peak'][i]:.0f} {d['phot_variable_best_class'][i]} {x}")
for p,per,j,n,fap in R[:36]: pr(j,f'pow{p:.3f} P{per:.6f} fap{fap:.1e}')
print('period histogram near aliases:'); pp=np.array([r[1] for r in R]); print([ (round(1/x,5),int((abs(1/pp-x)<.003).sum())) for x in (4,8,1,2,.0159,.0317)])
print('== too steady'); 
for j in np.argsort(run(np.log10(P['mad'])))[:8]: pr(j)
f,a=plt.subplots(6,6,figsize=(26,19))
for x,(p,per,j,n,fap) in zip(a.ravel(),R): t,fl,e=L[k[j]]; y=-2.5*np.log10(fl/np.median(fl)); ph=(t/per)%1; x.plot(np.r_[ph,ph+1],np.r_[y,y],'.',ms=5); x.set_ylim(np.percentile(y,99)+.02,np.percentile(y,1)-.02); x.set_title(f"{d['ra'][I[j]]:.4f} P={per:.5f} pow{p:.2f} G{g[j]:.1f}",fontsize=9)
plt.tight_layout(); plt.savefig('random/s5/per.png',dpi=48); plt.close()
# twins: different sources with the same light curve
T=cKDTree(np.c_[(d['ra'][I]-81.07)*np.cos(np.radians(7.79)),d['dec'][I]]); V=np.flatnonzero(ex>3); tw=[]
for a_,j in enumerate(V):
    for q in V[a_+1:]:
        t1,f1,_=L[k[j]]; t2,f2,_=L[k[q]]; u=np.round(t1,1); w=np.round(t2,1); c,i1,i2=np.intersect1d(u,w,return_indices=True)
        if len(c)>25: x,y=f1[i1]/np.median(f1),f2[i2]/np.median(f2); from scipy.stats import spearmanr; r=spearmanr(x,y)[0]; 
        else: continue
        if abs(r)>.75: tw.append((abs(r),r,j,q,len(c)))
tw.sort(reverse=True); print('== twins',len(tw))
for r in tw[:14]: i,l=I[r[2]],I[r[3]]; print(f"{r[1]:+.2f} n{r[4]} {d['ra'][i]:.4f} {d['dec'][i]:.4f} G{G[i]:.1f} {d['phot_variable_best_class'][i]} | {d['ra'][l]:.4f} {d['dec'][l]:.4f} G{G[l]:.1f} {d['phot_variable_best_class'][l]} sep {np.hypot(d['ra'][i]-d['ra'][l],d['dec'][i]-d['dec'][l])*3600:.0f}\"")
f,a=plt.subplots(1,2,figsize=(20,10)); m=G<17; a[0].scatter(d['ra'][m],d['dec'][m],s=np.clip(17-G[m],.2,9)**1.6); a[0].invert_xaxis(); a[1].scatter(d['ra'],d['dec'],s=.6); a[1].invert_xaxis(); plt.tight_layout(); plt.savefig('random/s5/sky.png',dpi=50)
