# a1_shapes.py : shape numbers of every Gaia DR4 G light curve against stars of like brightness; six lists; seed 19. Makes a1.txt, shapes.csv, a1_*.png
import csv,json,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from astropy.timeseries import LombScargle; from scipy.spatial import cKDTree
R=list(csv.DictReader(open('raw/gaia_dr4.csv'))); F=lambda c:np.array([float(r[c]) if r[c] else np.nan for r in R]); x,y=(F('ra')-54.6027)*np.cos(np.radians(-44.5419))*3600,(F('dec')+44.5419)*3600; nn=cKDTree(np.c_[x,y]).query(np.c_[x,y],k=2)[0][:,1]; ru=F('ruwe'); G=F('phot_g_mean_mag')
z=np.load('raw/lc.npz'); L={}; o=np.argsort(z['sid'],kind='stable'); s=z['sid'][o]
for i in np.split(o,np.flatnonzero(np.diff(s))+1):
    t,f,e=z['t'][i],z['f'][i],z['e'][i]; g=np.isfinite(t*f*e)&(f>0); j=np.argsort(t[g]); L[int(z['sid'][i[0]])]=(t[g][j],f[g][j],e[g][j])
A=[]; bad=0; few=0
for i,r in enumerate(R):
    c=L.get(int(r['source_id'])); 
    if c is None or len(c[0])<15: few+=1; continue
    if (np.isfinite(ru[i]) and ru[i]>1.4) or nn[i]<.5: bad+=1; continue
    t,f,e=c; m=np.median(f); q=f/m-1; A.append(dict(i=i,G=G[i],n=len(t),mad=1.4826*np.median(abs(q)),err=np.median(e/m)))
print('sources',len(R),'light curves',len(L),'fewer than 15 measurements',few,'thrown out (RUWE, neighbour)',bad,'judged',len(A)); g=np.array([a['G'] for a in A]); m=np.array([a['mad'] for a in A])
for a in A:
    k=abs(g-a['G'])<.4; k=k if k.sum()>8 else np.argsort(abs(g-a['G']))[:9]; a['usual']=float(np.median(m[k])); r=R[a['i']]; t,f,e=L[int(r['source_id'])]; M=np.median(f); q=f/M-1; s=np.hypot(e/M,a['usual']*.6); u=q/s; h=(t.min()+t.max())/2
    a['scatter']=a['mad']/a['usual']; a['smooth']=float(np.sum(np.diff(q)**2)/np.sum((q-q.mean())**2)); a['skew']=float(np.mean((u-np.median(u))**3)/np.mean((u-np.median(u))**2)**1.5); a['far']=int((abs(u)>5).sum()); a['low']=int((u<-5).sum()); a['high']=int((u>5).sum()); w=1/s**2; b=t<h; a['step']=float(abs(np.average(q[b],weights=w[b])-np.average(q[~b],weights=w[~b]))/np.sqrt(1/w[b].sum()+1/w[~b].sum()))if b.any() and (~b).any() else 0.
    fr=np.linspace(1/1000,20,400000); P=LombScargle(t,np.clip(q,np.median(q)-8*a['mad'],np.median(q)+8*a['mad']),s).power(fr); 
    for per in(31.4,15.6,8.14): P[abs(fr*per-1)<.02]=0
    j=P.argmax(); a['period']=float(1/fr[j]); a['power']=float(P[j])
lists=dict(scatter=lambda a:-a['scatter'],smooth=lambda a:a['smooth'],dips=lambda a:(-a['low'],a['skew']),flares=lambda a:(-a['high'],-a['skew']),step=lambda a:-a['step'],rhythm=lambda a:-a['power']*(a['n']-3)/(1.0001-a['power'])); seen={}
def txt(a): r=R[a['i']]; return f"{r['source_id']} {float(r['ra']):.5f} {float(r['dec']):.5f} G {a['G']:.2f} col {r['bp_rp'][:5]} plx {r['parallax'][:5]}+-{r['parallax_error'][:4]} pm {r['pmra'][:5]} {r['pmdec'][:5]} n {a['n']} mad {a['mad']:.4f} (x{a['scatter']:.1f}) err {a['err']:.4f} smooth {a['smooth']:.2f} low {a['low']} high {a['high']} step {a['step']:.1f} P {a['period']:.4f} power {a['power']:.2f} {r['phot_variable_flag']} {r['phot_variable_best_class']} q {r['classprob_dsc_combmod_quasar'][:5]}"
for n,k in lists.items():
    print('LIST',n)
    for a in sorted(A,key=k)[:8]: print('  ',txt(a)); seen.setdefault(a['i'],(a,[]))[1].append(n)
rn=[A[k] for k in np.random.default_rng(19).choice(len(A),30,replace=False)]; print('RANDOM'); [print('  ',txt(a)) for a in rn]
def gal(L2,out,nc=4):
    n=-(-len(L2)//nc); f,ax=plt.subplots(n,2*nc,figsize=(30,3*n),squeeze=False); [q.axis('off') for q in ax.flat]; ax=ax.reshape(-1,2)
    for (a,t0),(p,q) in zip(L2,ax):
        r=R[a['i']]; t,F_,e=L[int(r['source_id'])]; M=np.median(F_); v=F_/M; lo,hi=np.percentile(v,[1,99]); d=max(.02,hi-lo)*.35
        for b,X in((p,t),(q,t/a['period']%1)): b.axis('on'); b.errorbar(X,v,e/M,fmt='k.',ms=4,lw=.5); b.set_ylim(lo-d,hi+d); b.tick_params(labelsize=6); b.set_ylabel('flux / median',fontsize=6)
        p.set_title(f"{r['source_id']} G {a['G']:.1f} {t0}",fontsize=7); p.set_xlabel('Gaia time (days)',fontsize=6); q.set_title(f"folded {a['period']:.4f} d, power {a['power']:.2f}",fontsize=7); q.set_xlabel('phase',fontsize=6)
    plt.tight_layout(); plt.savefig(out,dpi=48)
S=[(a,'+'.join(t)) for a,t in seen.values()]; gal(S,'a1_strange.png'); gal([(a,'random') for a in rn],'a1_random.png')
w=csv.DictWriter(open('shapes.csv','w'),A[0]); w.writeheader(); w.writerows(A); print('different stars in the six lists',len(S))
