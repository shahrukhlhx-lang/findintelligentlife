import sys,csv; sys.path.insert(0,'./data/random')
import numpy as np; from scipy.spatial import cKDTree; from astropy.timeseries import LombScargle
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
r=list(csv.DictReader(open('random/s2/n.csv'))); F=lambda k:np.array([float(x[k]) if x[k] not in('','null') else np.nan for x in r])
ra,de,t,m,e,m2,e2,q=map(F,('ra','dec','mjd','w1mpro','w1sigmpro','w2mpro','w2sigmpro','qual_frame'))
x=(ra-44.0717)*np.cos(np.radians(36.7428))*3600; y=(de-36.7428)*3600
# friends-of-friends 3"
from scipy.sparse.csgraph import connected_components; from scipy.sparse import coo_matrix
P=cKDTree(np.c_[x,y]).query_pairs(1.5,output_type='ndarray'); n,l=connected_components(coo_matrix((np.ones(len(P)),(P[:,0],P[:,1])),shape=(len(x),)*2),directed=False)
S=[]
o=np.argsort(l); 
for i in np.split(o,np.flatnonzero(np.diff(l[o]))+1):
    i=i[(q[i]>0)&np.isfinite(e[i])]; 
    if len(i)<60: continue
    i=i[np.argsort(t[i])]; md=np.median(m[i]); mad=1.4826*np.median(abs(m[i]-md)); k=abs(m[i]-md)<8*max(mad,.02); i=i[k]
    ep=np.r_[0,np.cumsum(np.diff(t[i])>30)]; E=np.array([[t[i][ep==j].mean(),np.median(m[i][ep==j]),1.25*np.std(m[i][ep==j])/np.sqrt((ep==j).sum()),np.nanmedian(m2[i][ep==j])] for j in range(ep.max()+1)])
    f=np.linspace(.01,8,40000) ; p=LombScargle(t[i],m[i],nterms=1).power(f,method='fast'); 
    v=E[:,1]; dt=v-np.convolve(np.r_[v[0],v,v[-1]],[.25,.5,.25],'valid') if len(v)>4 else v*0; alt=np.mean(dt*(-1.)**np.arange(len(v)))
    S.append(dict(ra=np.median(ra[i]),dec=np.median(de[i]),x=np.median(x[i]),y=np.median(y[i]),m=md,c=md-np.nanmedian(m2[i]),n=len(i),mad=mad,err=np.median(e[i]),eps=np.std(E[:,1]),alt=alt,pow=p.max(),per=1/f[p.argmax()],E=E,i=i,ch=np.nanmean(((m[i]-np.median(m[i]))/e[i])**2)))
import pickle; pickle.dump((S,t,m,e,m2),open('random/s2/s.pkl','wb')); print(len(S),'sources',sum(s['n'] for s in S),'points')
def pr(o,t_): 
    print('==',t_)
    for j in o: s=S[j]; print(f"{s['ra']:.5f} {s['dec']:+.5f} W1 {s['m']:.2f} W1-W2 {s['c']:+.2f} n{s['n']} mad{s['mad']:.3f} err{s['err']:.3f} epochs sd{s['eps']:.3f} alt{s['alt']:+.4f} pow{s['pow']:.2f} P{s['per']:.5f} chi{s['ch']:.2f}")
g=lambda k:np.array([s[k] for s in S])
A=dict(period=np.argsort(-g('pow'))[:16],alternating=np.argsort(-abs(g('alt'))/np.maximum(g('eps'),.002))[:12],alt_abs=np.argsort(-abs(g('alt')))[:12],toosteady=np.argsort(g('ch'))[:12],epochs=np.argsort(-g('eps'))[:16])
for k,o in A.items(): pr(o,k)
f,a=plt.subplots(4,4,figsize=(20,13))
for z,j in zip(a.ravel(),A['period']): s=S[j]; ph=(t[s['i']]/s['per'])%1; ph2=(t[s['i']]/s['per']/2)%1; z.plot(ph2,m[s['i']],'.',ms=3); z.invert_yaxis(); z.set_title(f"{s['ra']:.4f} 2P={2*s['per']:.4f} W1={s['m']:.1f}",fontsize=9)
plt.tight_layout();plt.savefig('random/s2/per.png',dpi=50);plt.close()
f,a=plt.subplots(5,8,figsize=(26,15))
for z,j in zip(a.ravel(),list(A['epochs'])+list(A['alternating'])+list(A['alt_abs'])): s=S[j]; E=s['E']; z.errorbar(E[:,0],E[:,1],E[:,2],fmt='o-',ms=3,lw=.5); z.invert_yaxis(); z.set_title(f"{s['ra']:.4f} {s['dec']:.4f} W1={s['m']:.1f}",fontsize=8)
plt.tight_layout();plt.savefig('random/s2/ep.png',dpi=50);plt.close()
f,a=plt.subplots(1,2,figsize=(18,9)); sz=np.clip(13-g('m'),.3,9)**2*2; a[0].scatter(g('x')/60,g('y')/60,s=sz); a[0].invert_xaxis(); a[0].set_title('sky'); a[1].scatter(g('m'),g('eps'),s=8); a[1].set_yscale('log'); a[1].set_title('epoch scatter vs W1'); plt.tight_layout();plt.savefig('random/s2/sky.png',dpi=50)
