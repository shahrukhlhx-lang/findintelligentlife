import sys; sys.path.insert(0,'./data/random'); import os; os.chdir('./data')
from lcs import *
L=lcs(4); f,a=plt.subplots(3,3,figsize=(24,14))
for i,(r,s) in enumerate((('140.0303','5683274590639538048'),('139.9510','5683319842414951936'),('139.4482','5682895564070486912'))):
    if s in L: t,fl,e=L[s]; a[i,0].plot(t+2455197.5-2400000.5,-2.5*np.log10(fl/np.median(fl)),'k.'); a[i,0].invert_yaxis()
    a[i,0].set_title(r+' Gaia')
    z=list(csv.DictReader(open(f'random/s4/z_{r}.csv')))
    for o in sorted({x['oid'] for x in z}):
        v=np.array([(float(x['mjd']),float(x['mag'])) for x in z if x['oid']==o and int(x['catflags'])==0]); 
        if len(v)<20: continue
        b=[x['filtercode'] for x in z if x['oid']==o][0]; c=dict(zg=1,zr=2).get(b); 
        if c: a[i,c].plot(v[:,0],v[:,1],'.',ms=3,label=o); a[i,c].legend(fontsize=6); a[i,c].set_title(b)
for x in a[:,1:].ravel(): x.invert_yaxis()
plt.tight_layout(); plt.savefig('random/s4/three.png',dpi=48)
