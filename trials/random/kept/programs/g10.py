import csv,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
R=list(csv.DictReader(open('s10/tr.csv'))); g=lambda k:np.array([float(x[k]) if x[k] not in('','NaN','Infinity','inf','nan') else np.nan for x in R]); ra,de,a,b,i,z=map(g,['ra','dec','mag_g','mag_r','mag_i','mag_z']); ty=np.array([x['type'] for x in R]); mb=g('maskbits'); nob=np.min([g('nobs_g'),g('nobs_r'),g('nobs_z')],0)
k=(np.hypot((ra-296.9342)*np.cos(np.radians(56.3)),de+56.3008)<.2)&(nob>0)&(mb==0)&(g('snr_g')>5)&(g('snr_r')>5); print('usable',k.sum(),'stars',(k&(ty=='PSF')).sum())
x=a-b; y=b-z; fig,ax=plt.subplots(figsize=(11,11)); s=k&(ty=='PSF'); ax.plot(x[s],y[s],'k.',ms=2); ax.plot(x[k&~s],y[k&~s],'r.',ms=1,alpha=.4); ax.set_xlim(-2,4); ax.set_ylim(-2,4); ax.set_xlabel('g-r'); ax.set_ylabel('r-z'); plt.savefig('s10/cc.png',dpi=60)
I=np.flatnonzero(s&(z<20.5)); 
from scipy.spatial import cKDTree
P=np.c_[x[I],y[I]]; d=cKDTree(P).query(P,k=6)[0][:,5]
for j in np.argsort(-d)[:22]: q=I[j]; print('%.5f %.5f g %.2f r %.2f i %.2f z %.2f  g-r %.2f r-z %.2f lonely %.2f nobs %s'%(ra[q],de[q],a[q],b[q],i[q],z[q],x[q],y[q],d[j],[R[q][n] for n in('nobs_g','nobs_r','nobs_i','nobs_z')]))
h=np.hypot((ra-296.6138)*.555,de+56.199)*3600; q=np.nanargmin(h); print('pink',h[q],R[q])
