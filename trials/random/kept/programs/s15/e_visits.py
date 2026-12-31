# e_visits.py : shot 15: middle W1, W2 and colour per visit for the three odd things
import csv,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
T=list(csv.DictReader(open('neo.csv'))); lab=np.load('lab.npz')['lab']; g=lambda c:np.array([float(r[c]) if r[c] not in('','null') else np.nan for r in T]); t,w1,e1,w2,e2,qf=map(g,'mjd w1mpro w1sigmpro w2mpro w2sigmpro qual_frame'.split()); cc=np.array([r['cc_flags'][:2]=='00' for r in T]); mad=lambda v:1.4826*np.median(abs(v-np.median(v)))
O={int(float(r['id'])):r for r in csv.DictReader(open('objects.csv'))}; fig,ax=plt.subplots(3,1,figsize=(12,13))
for j,a in zip((210,242,222),ax):
    m=(lab==j)&cc&(qf>0)&np.isfinite(w1+w2+e1+e2); o=np.argsort(t[m]); tt,a1,a2=t[m][o],w1[m][o],w2[m][o]; v=np.r_[0,np.cumsum(np.diff(tt)>10)]; V=[]
    for u in np.unique(v):
        s=v==u
        if s.sum()>=5: f=1.2533/np.sqrt(s.sum()); V.append((np.median(tt[s]),s.sum(),np.median(a1[s]),mad(a1[s])*f,np.median(a2[s]),mad(a2[s])*f,np.median((a1-a2)[s]),mad((a1-a2)[s])*f))
    V=np.array(V); chi=lambda y,e:(((y-np.average(y,weights=1/e**2))/e)**2).sum()/(len(y)-1); E=lambda c:np.maximum(V[:,c],.01 if j==210 else .03)
    print(j,O[j]['ra'],O[j]['dec'],'n',m.sum(),'visits',len(V),'W1 %.3f W2 %.3f'%(np.median(a1),np.median(a2)),'visit range W1 %.2f W2 %.2f colour %.2f'%tuple(np.ptp(V[:,c]) for c in(2,4,6)),'chi2/visit W1 %.1f W2 %.1f colour %.1f'%tuple(chi(V[:,c],E(c+1)) for c in(2,4,6)),'typical single error W1 %.3f W2 %.3f'%(np.median(e1[m]),np.median(e2[m])))
    for c,q,n in((2,'b','W1'),(4,'r','W2')): a.errorbar(V[:,0],V[:,c],V[:,c+1],fmt=q+'o-',ms=4,label=n)
    a.invert_yaxis(); a.legend(); a.set(xlabel='date (MJD)',ylabel='mag (Vega)',title=f"NEOWISE at {float(O[j]['ra']):.5f} +{float(O[j]['dec']):.5f}: middle of each visit")
plt.tight_layout(); plt.savefig('odd3.png',dpi=60)
