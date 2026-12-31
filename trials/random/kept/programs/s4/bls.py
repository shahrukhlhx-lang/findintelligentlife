import sys; sys.path.insert(0,'.'); import os; import csv,numpy as np; from astropy.timeseries import BoxLeastSquares; import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
os.chdir('./data'); sys.path.insert(0,'random'); from lcs import lcs
T=[];Y=[];B=[]
t,fl,e=lcs(4)['5683319842414951936']; T.append(t+2455197.5);Y.append(-2.5*np.log10(fl));B.append(np.zeros(len(t)))
z=list(csv.DictReader(open('random/s4/z_139.9510.csv')))
for n,b in enumerate(('zg','zr','zi')):
    v=np.array([(float(x['hjd']),float(x['mag'])) for x in z if x['filtercode']==b and int(x['catflags'])==0]); T.append(v[:,0]);Y.append(v[:,1]);B.append(np.full(len(v),n+1))
Y2=[]
for a,y in zip(T,Y): # remove slow trend by running median
    Y2.append(np.array([q-np.median(y[abs(a-w)<200]) for q,w in zip(y,a)]))
t=np.concatenate(T); y=np.concatenate(Y2); b=np.concatenate(B); best=(0,)
bl=BoxLeastSquares(t,-y,.02)
for dur in(.08,.15,.25,.4):
    P=np.exp(np.linspace(np.log(.6),np.log(30),400000)); p=bl.power(P,dur,objective='snr') if 0 else bl.power(P,dur); j=p.power.argmax(); print(dur,P[j],p.power[j],p.depth[j]); best=max(best,(p.power[j],P[j],float(p.transit_time[j])))
_,P,t0=best; f,a=plt.subplots(1,2,figsize=(20,6))
for n,m in(1,2),(2,1): a[0 if n==1 else 1].scatter(((t-t0)/(n*P)+.25)%1,y,c=b,s=6,cmap='tab10'); 
for x in a: x.invert_yaxis()
a[0].set_title(f'P={P:.5f}'); a[1].set_title(f'2P={2*P:.5f}'); plt.tight_layout(); plt.savefig('random/s4/bls.png',dpi=48)
