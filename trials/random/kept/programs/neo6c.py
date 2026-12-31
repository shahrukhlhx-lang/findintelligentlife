import numpy as np, pyarrow.csv as pc, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from scipy.spatial import cKDTree
z=np.load('s6/o.npz'); S,lab,mjd,w1,w2,x,y=[z[k] for k in('S','lab','mjd','w1','w2','x','y')]
t=pc.read_csv('s6/neo.csv'); s1=np.array(t['w1snr'].to_pylist(),float); s2=np.array(t['w2snr'].to_pylist(),float); so=np.array(t['sso_flg'].to_pylist(),float)
qi=np.array(t['qi_fact'].to_pylist(),float); cc=np.array(t['cc_flags'].to_pylist(),str); qf=np.array(t['qual_frame'].to_pylist(),float); rc=np.array(t['w1rchi2'].to_pylist(),float)
C=np.c_[S[:,1]*-1,S[:,2]]; d,_=cKDTree(C[S[:,3]>40]).query(np.c_[x,y])
print('sso flagged',int((so>0).sum()))
b=(d>12)&((s2>8)|(s1>9))&(qi>0)&(qf>0)&(np.char.count(cc.astype(str),'0')==4)&(np.nan_to_num(rc)<3)
print('bright clean orphans',b.sum())
i=np.flatnonzero(b); i=i[np.argsort(mjd[i])]
fig,a=plt.subplots(1,2,figsize=(18,9)); o=lab<0
a[0].hist2d(-x[o],y[o],bins=72,cmap='viridis'); a[1].scatter(-x[b],y[b],c=mjd[b],s=9); plt.savefig('s6/b.png',dpi=60)
from collections import Counter
fr=np.round(mjd,3); c=Counter(fr[b]); print('worst frames',c.most_common(6))
b&=np.array([c[f]<12 for f in fr]); print('left',b.sum(),'flagged asteroid rows by mjd', [(round(mjd[k],2),round(-x[k]),round(y[k]),w2[k]) for k in np.flatnonzero(so>0)][:40])
# straight tracks within one visit
v=np.round(mjd/8); 
for a in np.unique(v[b]):
    i=np.flatnonzero(b&(v==a)); best=(0,)
    for p in i:
        for q in i:
            dt=mjd[q]-mjd[p]
            if dt<=.1: continue
            vx,vy=(x[q]-x[p])/dt,(y[q]-y[p])/dt
            if np.hypot(vx,vy)>2500: continue
            r=np.hypot(x[i]-x[p]-vx*(mjd[i]-mjd[p]),y[i]-y[p]-vy*(mjd[i]-mjd[p]))<4
            n=len(set(np.round(mjd[i][r],2)))
            if n>best[0]: best=(n,vx,vy,i[r])
    if best[0]>=4: print('track',a*8,best[0],'v %.0f %.0f'%(best[1],best[2]),[(round(-x[k]),round(y[k]),w1[k],w2[k],int(so[k])) for k in best[3]])
