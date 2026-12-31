import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
z=np.load('s6/o.npz'); S,lab,mjd,w1,w2=[z[k] for k in('S','lab','mjd','w1','w2')]
q=S[:,7]/np.maximum(S[:,8],.003); g=S[(S[:,4]<15.3)&(S[:,3]>100)]; qg=g[:,7]/np.maximum(g[:,8],.003)
print('bright enough',len(g))
top=g[np.argsort(-qg)[:25]]; rs=np.random.default_rng().choice(len(g),min(30,len(g)),replace=False)
bl=g[np.argsort(-(g[:,12]/g[:,6]))[:15]]; fa=g[np.argsort(-(g[:,11]/g[:,6]))[:15]]
def gal(L,out):
    fig,a=plt.subplots(6,5,figsize=(20,18)); 
    for s,ax in zip(L,a.flat):
        m=(lab==s[0])&np.isfinite(w1); ax.plot(mjd[m],w1[m],'k.',ms=2); 
        v=np.floor((mjd[m]-56600)/60); u=np.unique(v); ax.plot([np.median(mjd[m][v==k]) for k in u],[np.median(w1[m][v==k]) for k in u],'r-',lw=1)
        ax.set_title('%d %.4f %.4f W1=%.2f'%(s[0],s[14],s[15],s[4]),fontsize=8); lo,hi=np.percentile(w1[m],[1,99]); ax.set_ylim(hi+.1,lo-.1)
    plt.tight_layout(); plt.savefig(out,dpi=60)
gal(top,'s6/top.png'); gal(g[rs],'s6/rand.png'); gal(np.r_[bl,fa],'s6/out.png')
for n,L in(('bright',bl),('faint',fa)):
  print(n); [print(int(s[0]),'%.5f %.5f'%(s[14],s[15]),*['%.3f'%k for k in s[4:14]]) for s in L[:8]]
print('top'); [print(int(s[0]),'%.5f %.5f'%(s[14],s[15]),int(s[3]),*['%.3f'%k for k in s[4:14]]) for s in top]
c=S[(S[:,4]<16)]; print('red'); [print(int(s[0]),'%.5f %.5f'%(s[14],s[15]),*['%.3f'%k for k in s[4:14]]) for s in c[np.argsort(-c[:,10])[:8]]]
