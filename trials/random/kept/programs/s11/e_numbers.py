# e_numbers.py : the numbers of the three odd things of shot 11, and one picture of each curve
from pages import lcs; import numpy as np,csv,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
L=lcs(11); P={r['source_id']:r for r in csv.DictReader(open('picked.csv'))}; J=['2047770076669302400','2047768083811580160','2047747536656080896']; fig,ax=plt.subplots(3,1,figsize=(13,12))
for s,a in zip(J,ax):
    t,f,e=L[s]; m=25.6874-2.5*np.log10(f); em=1.0857*e/f; r=P[s]; c=(m.min()+m.max())/2; hi=m<c
    print(s,r['ra'],r['dec'],'n',len(m),'median %.3f'%np.median(m),'err %.3f'%np.median(em)); print('  bright group n',hi.sum(),'median %.3f spread %.3f'%(np.median(m[hi]),m[hi].std()),' faint group n',(~hi).sum(),'median %.3f spread %.3f'%(np.median(m[~hi]),m[~hi].std()))
    d=np.diff(t); k=(d<.3)&(hi[1:]!=hi[:-1]); print('  neighbours in time <0.3 d:',(d<.3).sum(),'of these jumping between the groups:',k.sum(),'shortest %.3f d'%(d[k].min() if k.any() else np.nan)); print('  ',' '.join('%.2f:%.2f'%q for q in zip(t,m)))
    a.errorbar(t,m,em,fmt='k.'); a.invert_yaxis(); rr=float(r['ps1_r']); a.axhline(rr,color='orange',label=f'Pan-STARRS DR1 r = {rr}'); a.legend(); a.set(xlabel='days since 2010.0',ylabel='Gaia G (mag)',title=f"Gaia DR4 {s} at {r['ra']} +{r['dec']}")
plt.tight_layout(); plt.savefig('odd3.png',dpi=65)
