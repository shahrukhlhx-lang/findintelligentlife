import csv,numpy as np,math
from scipy.spatial import cKDTree
from scipy.sparse.csgraph import connected_components
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
import pyarrow.csv as pc
t=pc.read_csv('s6/neo.csv'); g=lambda c:np.array(t[c].to_pylist(),dtype=float)
ra,de,mjd,w1,e1,w2,e2,rc=map(g,['ra','dec','mjd','w1mpro','w1sigmpro','w2mpro','w2sigmpro','w1rchi2'])
cc=np.array(t['cc_flags'].to_pylist(),dtype=object)
r0,d0=6.3023,-12.5024; x=(ra-r0)*math.cos(math.radians(d0))*3600; y=(de-d0)*3600
print('rows',len(ra),'mjd',mjd.min(),mjd.max())
# density clustering: greedy, brightest density peaks
T=cKDTree(np.c_[x,y]); n=np.array(T.query_ball_point(np.c_[x,y],2.0,return_length=True)); lab=-np.ones(len(x),int); k=0; C=[]
for i in np.argsort(-n):
    if lab[i]>=0 or n[i]<8: continue
    q=[j for j in T.query_ball_point([x[i],y[i]],3.5) if lab[j]<0]
    if len(q)<12: continue
    lab[q]=k; C.append((np.median(x[q]),np.median(y[q]),len(q))); k+=1
print('objects',k,'orphans',(lab<0).sum())
ep=np.unique(np.round(mjd/20)); 
S=[]
for j in range(k):
    m=(lab==j)&np.isfinite(w1); mm=(lab==j)
    if m.sum()<12: continue
    med=np.median(w1[m]); 
    # visits
    v=np.floor((mjd[m]-56600)/ 60); u=np.unique(v); vm=np.array([np.median(w1[m][v==a]) for a in u if (v==a).sum()>4]); vt=np.array([np.median(mjd[m][v==a]) for a in u if (v==a).sum()>4]); ve=np.array([1.2533*1.4826*np.median(abs(w1[m][v==a]-np.median(w1[m][v==a])))/np.sqrt((v==a).sum()) for a in u if (v==a).sum()>4])
    S.append((j,C[j][0]/-1,C[j][1],m.sum(),med,1.4826*np.median(abs(w1[m]-med)),np.nanmedian(e1[m]),vm.std() if len(vm)>3 else 0,np.nanmedian(ve) if len(ve) else 0,np.ptp(vm) if len(vm)>3 else 0, np.nanmedian(w1[mm]-w2[mm]),np.nanmax(w1[m])-med,med-np.nanmin(w1[m]),np.nanmedian(rc[mm]), r0+C[j][0]/3600/math.cos(math.radians(d0)), d0+C[j][1]/3600))
S=np.array(S); np.savez('s6/o.npz',S=S,lab=lab,x=x,y=y,mjd=mjd,w1=w1,w2=w2,e1=e1)
print('with light curve',len(S))
fig,a=plt.subplots(2,2,figsize=(16,15))
o=lab<0; a[0,0].plot(-x[o],y[o],'k,'); a[0,0].plot(-x[~o],y[~o],'r,',alpha=.3); a[0,0].set_title('all single detections; black=orphans')
a[0,1].scatter(mjd[o],y[o],s=1); a[0,1].set_title('orphans: time vs y')
a[1,0].scatter(S[:,4],S[:,5]/S[:,6],s=6,label='scatter/err'); a[1,0].scatter(S[:,4],S[:,7]/np.maximum(S[:,8],.003),s=6,c='r',label='visit std/err'); a[1,0].legend(); a[1,0].set_yscale('log')
a[1,1].scatter(S[:,4],S[:,10],s=6); a[1,1].set_title('W1-W2'); plt.tight_layout(); plt.savefig('s6/a.png',dpi=70)
q=S[:,7]/np.maximum(S[:,8],.003)
print('id ra dec n med mad err vstd verr vptp w1-w2 fade bright rchi2')
for s in S[np.argsort(-q)[:25]]: print(int(s[0]),'%.5f %.5f'%(s[14],s[15]),int(s[3]),*['%.3f'%z for z in s[4:14]])
