# the 7,005 objects of look 4 with their ZTF matches, by the same rule as the first look. No light curve is read here.
import csv,pathlib,numpy as np
from scipy.spatial import cKDTree
D=pathlib.Path(__file__).parent; R=D.parents[1]/'data/random/s4'; fl=lambda s:float(s) if s not in('','null','nan') else np.nan
d=list(csv.DictReader(open(R/'g.csv'))); z=list(csv.DictReader(open(R/'z.csv'))); C=np.cos(np.radians(15.885)); X=lambda q:np.array([((fl(r['ra'])-139.5519)*C*3600,(fl(r['dec'])+15.885)*3600) for r in q])
full=X(d); nb=[len(q)-1 for q in cKDTree(full).query_ball_point(full,5)]; M={}
for b in('zg','zr'):
    q=[r for r in z if r['filtercode']==b and fl(r['ngoodobsrel'])>40]; S,I=cKDTree(X(q)).query(full); M[b]=[q[i] if s<1.2 else None for s,i in zip(S,I)]
n=0; w=csv.writer(open(D/'pair-all-objects.csv','w')); w.writerow('source_id ra dec G bp_rp class neighbours5 oid_g g oid_r r'.split())
for i in sorted(range(len(d)),key=lambda i:int(d[i]['source_id'])):
    r=d[i]; g,rr=M['zg'][i],M['zr'][i]
    if rr is None or not np.isfinite(fl(r['bp_rp'])+fl(r['phot_rp_mean_mag'])): continue
    n+=1; w.writerow([r['source_id'],r['ra'],r['dec'],r['phot_g_mean_mag'],r['bp_rp'],r['phot_variable_best_class'],nb[i],g['oid'] if g else '',g['medianmag'] if g else '',rr['oid'],rr['medianmag']])
print('objects',n)
