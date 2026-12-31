import csv,sys,numpy as np; from astropy.timeseries import LombScargle; import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
r=list(csv.DictReader(open(sys.argv[1]))); fmin,fmax=float(sys.argv[3]),float(sys.argv[4]); f,a=plt.subplots(2,3,figsize=(20,9)); 
for c,b in enumerate(('zg','zr','zi')):
    T,M,E=[],[],[]
    for o in {x['oid'] for x in r if x['filtercode']==b}:
        v=np.array([(float(x['hjd']),float(x['mag']),float(x['magerr'])) for x in r if x['oid']==o and int(x['catflags'])==0])
        if len(v)<30: continue
        T+=list(v[:,0]);M+=list(v[:,1]-np.median(v[:,1]));E+=list(v[:,2])
    if not T: continue
    T,M,E=map(np.array,(T,M,E)); k=abs(M)<6*1.4826*np.median(abs(M))+.01; T,M,E=T[k],M[k],E[k]; fr=np.linspace(fmin,fmax,200000); L=LombScargle(T,M,E); p=L.power(fr); P=1/fr[p.argmax()]
    q=p.copy(); s=[]
    for _ in range(5): j=q.argmax(); s.append((round(1/fr[j],4),round(q[j],3))); q[abs(fr-fr[j])<.003]=0
    print(b,len(T),'sd %.3f'%M.std(),[(float(x),float(y)) for x,y in s]); a[0,c].plot(T-2458000,M,'.',ms=3); a[0,c].invert_yaxis(); a[1,c].plot((T/P)%1,M,'.',ms=3); a[1,c].invert_yaxis(); a[1,c].set_title(f'{b} P={P:.4f}')
plt.tight_layout(); plt.savefig(sys.argv[2],dpi=50)
