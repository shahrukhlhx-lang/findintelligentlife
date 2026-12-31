# b2_rings.py : ring search again with centres every 1 arcsec (b_regular.py used 2 arcsec and missed a planted ring, see noise.txt); test, real sky, 100 artificial skies (seed 29)
import csv,numpy as np
s=open('b_regular.py').read(); s=s[:s.index('P=np.c_[x,y]')].replace('np.arange(-719,720,2.)','np.arange(-719,720,1.)'); exec(s)
P=np.c_[x,y]; t=np.arange(9)*40*np.pi/180; ok=0; g=np.random.default_rng(2929)
for _ in range(20):
    a,b=g.uniform(-400,400,2); q=np.c_[a+18*np.cos(t),b+18*np.sin(t)]+g.normal(0,.15,(9,2)); ok+=any(np.hypot(v[2]-a,v[3]-b)<3 for v in rings(np.vstack([P,q])))
print('planted rings of 9 found:',ok,'of 20',flush=True)
C=rings(P); print('real sky',len(C),C,flush=True); g=np.random.default_rng(29); N=[]
for _ in range(100):
    r=720*np.sqrt(g.random(len(P))); a=2*np.pi*g.random(len(P)); c=rings(np.c_[r*np.cos(a),r*np.sin(a)]); N.append((len(c),max([o[0] for o in c],default=0)))
N=np.array(N); print('artificial number: median %.0f 95th %.0f, as many or more in %d of 100; most members 95th %.0f, as many or more in %d of 100'%(np.median(N[:,0]),np.percentile(N[:,0],95),(N[:,0]>=len(C)).sum(),np.percentile(N[:,1],95),(N[:,1]>=max([o[0] for o in C],default=0)).sum()))
# fairer comparison: galaxies crowd together, so shift each object by up to 60 arcsec instead of a wholly random place
N=[]
for _ in range(100): c=rings(P+g.uniform(-60,60,P.shape)); N.append(len(c))
print('objects shifted by up to 60 arcsec: median %.0f 95th %.0f, as many or more in %d of 100'%(np.median(N),np.percentile(N,95),(np.array(N)>=len(C)).sum()))
W=csv.writer(open('rings.csv','w')); W.writerow('members largest_gap_deg ra dec x_arcsec y_arcsec radius_arcsec'.split()); [W.writerow([c[0],round(c[1]),round(RA+c[2]/cd/3600,5),round(DE+c[3]/3600,5),c[2],c[3],round(c[4],1)]) for c in C]
