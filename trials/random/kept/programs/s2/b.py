import pickle,numpy as np; import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
S,t,m,e,m2=pickle.load(open('random/s2/s.pkl','rb')); G=[s for s in S if 8.2<s['m']<11.8 and s['eps']<.011 and len(s['E'])==max(len(q['E']) for q in S)]
print(len(G),'alt<0:',sum(s['alt']<0 for s in G)); M=np.array([s['E'][:,1]-s['m'] for s in G]); M2=np.array([s['E'][:,3]-np.nanmedian(s['E'][:,3]) for s in G]); c=np.median(M,0); c2=np.nanmedian(M2,0); T=G[0]['E'][:,0]
print(np.round(T)); print(np.round(c*1000,1)); print(np.round(c2*1000,1)); print('err mmag',np.round(1250*M.std(0)/np.sqrt(len(G)),2))
from astropy.timeseries import LombScargle
f,a=plt.subplots(1,3,figsize=(20,6)); a[0].plot(T,c*1000,'o-',label='W1');a[0].plot(T,c2*1000,'s-',label='W2');a[0].legend(); a[0].set_title('median of field stars, mmag')
for ax,r in((a[1],44.1002),(a[2],43.60294)):
    s=min(S,key=lambda q:abs(q['ra']-r)); i=s['i']; f_=np.linspace(.005,12,400000); L=LombScargle(t[i],m[i],e[i]); p=L.power(f_); o=np.argsort(-p)[:2000]; seen=[]
    for j in o:
        if all(abs(f_[j]-x)>.02 for x in seen): seen.append(f_[j])
        if len(seen)==6: break
    print(r,s['dec'],[(round(1/x,5),round(float(L.power(x)),3)) for x in seen],'FAP',L.false_alarm_probability(p.max(),maximum_frequency=12)); P=1/seen[0]; ax.plot((t[i]/P)%1,m[i],'.'); ax.plot((t[i]/P)%1+1,m2[i],'.'); ax.set_title(f'{r} P={P:.5f} left W1 right W2')
plt.tight_layout(); plt.savefig('random/s2/b.png',dpi=50)
