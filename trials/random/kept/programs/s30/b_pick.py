# b_pick.py : colour distances by the plan; picks.csv (30 extremes, 30 random with seed 30) and colours.png
import csv,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
R=list(csv.DictReader(open('raw/ps1_mean.csv'))); f=lambda k:np.array([float(r[k] or 'nan') for r in R]); M={};E={}
for b in'grizy':
    m,e,n=f(b+'MeanPSFMag'),f(b+'MeanPSFMagErr'),f(b+'MeanPSFMagNpt'); ok=(m>5)&(m<30)&(e>=0)&(e<.05)&(n>=3); M[b]=np.where(ok,m,np.nan); E[b]=np.where(ok,np.hypot(e,.01),np.nan)
n=sum(np.isfinite(M[b]).astype(int) for b in'grizy'); gi=M['g']-M['i']; base=(n>=4)&np.isfinite(gi)&(f('rMeanPSFMag')<=20.5); print('rows',len(R),'with >=4 good colours',(n>=4).sum(),'with g-i, rated',base.sum())
C={'g-r':'gr','r-i':'ri','i-z':'iz','z-y':'zy'}; D={}; o=np.where(base)[0]; o=o[np.argsort(gi[o])]
for k,(a,b) in C.items():
    c=M[a]-M[b]; d=np.full(len(R),np.nan); v=c[o]; sg=[]
    for j,i in enumerate(o):
        s=max(0,min(j-150,len(o)-301)); w=v[s:s+301]; q=gi[o][s:s+301]; g=np.isfinite(w); p=np.polyfit(q[g],w[g],1) if g.sum()>20 else [0,np.nanmedian(w)]; mm=np.nanmedian(w)
        # running median as planned
        ss=1.4826*np.nanmedian(abs(w-mm)); sg.append(ss); d[i]=(c[i]-mm)/max(np.hypot(E[a][i],E[b][i]),ss,1e-3)
    D[k]=d; print(k,'usual scatter %.3f'%np.nanmedian(sg),'beyond 4:',(abs(d)>4).sum(),'beyond 10:',(abs(d)>10).sum())
A=np.abs(np.array([D[k] for k in C])); Z=np.where(np.isfinite(A),A,0); q=base&(((Z>4).sum(0)>=2)|(Z.max(0)>10)); S=np.where(base,Z.sum(0),0); print('objects that pass the limit',q.sum())
order=[int(i) for i in np.argsort(-S) if base[i]]; top=[i for i in order if q[i]][:20]; fill=[i for i in order if i not in top][:20-len(top)]
blue=[int(i) for i in o if i not in top+fill][:5]; red=[int(i) for i in o[::-1] if i not in top+fill][:5]; g=np.random.default_rng(30); rest=[int(i) for i in o if i not in top+fill+blue+red]; rnd=[int(i) for i in g.choice(rest,30,replace=False)]
W=csv.writer(open('picks.csv','w')); W.writerow('n kind objID ra dec g r i z y g-i d_g-r d_r-i d_i-z d_z-y sum i_psf_minus_kron npt std_grizy'.split())
for k_,(k,i) in enumerate([('distance',i) for i in top]+[('next',i) for i in fill]+[('bluest',i) for i in blue]+[('reddest',i) for i in red]+[('random',i) for i in rnd],1):
    r=R[i]; row=[k_,k,r['objID'],round(float(r['raMean']),5),round(float(r['decMean']),5)]+[round(float(r[b+'MeanPSFMag']),2) for b in'grizy']+[round(gi[i],2)]+[round(D[c][i],1) for c in C]+[round(S[i],1),round(float(r['iMeanPSFMag'])-float(r['iMeanKronMag']),2),'/'.join(r[b+'MeanPSFMagNpt'] for b in'grizy'),'/'.join('%.2f'%float(r[b+'MeanPSFMagStd']) for b in'grizy')]; W.writerow(row); print(*row[:2],*row[3:]) if k_<=30 else 0
fig,ax=plt.subplots(1,3,figsize=(18,6.2)); X=lambda k:M[C[k][0]]-M[C[k][1]]
for a,(x,y) in zip(ax,(('g-r','r-i'),('r-i','i-z'),('i-z','z-y'))):
    a.plot(X(x)[o],X(y)[o],'k.',ms=2); s=top+fill+blue+red; a.plot(X(x)[s],X(y)[s],'ro',mfc='none'); a.set_xlabel(x+' (mag)'); a.set_ylabel(y+' (mag)')
    for j,i in enumerate(s,1): a.annotate(str(j),(X(x)[i],X(y)[i]),fontsize=8,color='m') if np.isfinite(X(x)[i]+X(y)[i]) else 0
fig.suptitle('Shot 30: Pan-STARRS DR2 mean colours, circle 0.2 deg; red: the 30 extremes'); fig.tight_layout(); fig.savefig('colours.png',dpi=65)
