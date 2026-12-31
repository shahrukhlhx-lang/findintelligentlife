# h_common.py : (1) for every scan day, how many stars are off by more than 8% (5 sigma) together; (2) how many stars have single passages with almost no light (below 20%), and at which times
import csv,pathlib,numpy as np
from scipy.spatial import cKDTree
H=pathlib.Path(__file__).parent; L=dict(np.load(H/'lc.npz')); S={int(r['source_id']):(float(r['ra']),float(r['dec']),float(r['phot_g_mean_mag'] or 99),float(r['ruwe'] or 9)) for r in csv.DictReader(open(H/'raw/gaia3.csv'))}
o=np.argsort(L['sid'],kind='stable'); u,st=np.unique(L['sid'][o],return_index=True); B=np.r_[1719,np.arange(1725,3600,5.)]; up=np.zeros(len(B)); dn=up.copy(); al=up.copy(); low=[]
D=[(3243.5,3245),(3248.4,3250.1),(3156.5,3157.5)]; hit={d:[] for d in D}
for i,k in zip(u,np.split(o,st[1:])):
    if S[i][3]>1.4 or S[i][2]>19: continue
    t,y,e=[L[q][k].astype(float) for q in 'tfe']; g=np.isfinite(t+y+e)&(e>0); t,y,e=t[g],y[g],e[g]
    if len(t)<15: continue
    m=np.median(y); y,e=y/m,e/m; q=np.digitize(t,B)-1
    for v in set(q): w=q==v; d=np.median(y[w])-1; s=np.median(e[w]); al[v]+=1; up[v]+=(d>.08)&(d>5*s); dn[v]+=(d<-.08)&(d<-5*s)
    for d in D: w=(t>d[0])&(t<d[1]); hit[d].append((i,np.median(y[w])-1 if w.sum()>2 else np.nan))
    for a,b,c in zip(t[y<.2],y[y<.2],e[y<.2]): low.append((round(a,3),i,round(S[i][0],5),round(S[i][1],5),round(S[i][2],2),round(b,3),round(c,3)))
print('stars brighter than 19 used',int(al.max())); print('5-day bins with most jumps up: day, up, down, stars seen'); [print('  ',B[j],int(up[j]),int(dn[j]),int(al[j]),f'{100*up[j]/al[j]:.1f}%') for j in np.argsort(-up/np.maximum(al,1))[:8]]; print('typical share up',round(100*np.median((up/al)[al>500]),2),'%')
for d in D: v=np.array([x[1] for x in hit[d]]); print(d,'stars',np.isfinite(v).sum(),'up by >8%',(v>.08).sum(),'down',(v<-.08).sum())
low.sort(); print('passages with less than 20% of the light:',len(low),'in',len({x[1] for x in low}),'stars'); [print('  ',*x) for x in low[:60]]
