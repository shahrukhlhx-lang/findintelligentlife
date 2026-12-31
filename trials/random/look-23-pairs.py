"""Look 23, 31 December 2026: do the readings with almost no light have a second reading of the same star in the same pass? Asked after Codex named the point."""
import numpy as np, csv
z=dict(np.load('data/random/s23/lc.npz')); s,t,f,e=(z[k] for k in ('sid','t','f','e')); f=f.astype(float); e=e.astype(float)
g=np.isfinite(t.astype(float)+f+e)&(f>0); s,t,f,e=s[g],t[g].astype(float),f[g],e[g]; o=np.lexsort((t,s)); s,t,f,e=s[o],t[o],f[o],e[o]
ids,st,n=np.unique(s,return_index=True,return_counts=True); med=np.array([np.median(f[a:a+b]) for a,b in zip(st,n)]); y=f/np.repeat(med,n)
d=np.diff(t)*86400; same=(s[1:]==s[:-1]); c=same&(d<100)
print('readings',len(t),'stars',len(ids),'pairs closer than 100 s:',c.sum(),'in stars',len(set(s[1:][c])))
print('gaps s, histogram:',np.histogram(d[c],[0,1,5,10,15,20,25,30,40,60,100])[0],'next gap above 100 s: %.0f s'%d[same&(d>=100)].min())
low=[r for r in csv.DictReader(open('site/looks/evidence/look-23/1-almost-gone.csv'))]
for r in low:
    k=np.flatnonzero((s==int(r['gaia_dr4_source_id']))&(abs(t-float(r['gaia_time_days']))<2e-3)); print(r['gaia_dr4_source_id'],r['date'],'neighbour',r['light_of_gaia_neighbour_within_1_arcsec'] or 'none',[(round((t[i]-t[k[0]])*86400,1),round(y[i],3)) for i in k])
i=np.flatnonzero(c); a,b=np.minimum(y[i],y[i+1]),np.maximum(y[i],y[i+1]); print('all pairs: fainter one, share below 0.2: %d; 0.2-0.5: %d; 0.5-0.8: %d; above 0.8: %d'%tuple(np.histogram(a,[0,.2,.5,.8,9])[0]),'brighter one median %.3f'%np.median(b))
L=y<.2; tw=np.zeros(len(y),bool); tw[i]=True; tw[i+1]=True; print('readings below 0.2 in ALL stars:',L.sum(),'of them with a twin',(L&tw).sum()); br=np.repeat(n,n)>=5; print('share of readings with a twin, all:%.5f'%tw.mean())
# after a check by another agent, 31 December 2026: which of the two readings comes first, and the readings without a twin
q=[(y[j],y[j+1]) for j in i if min(y[j],y[j+1])<.8*max(y[j],y[j+1])]; print('close pairs with a clearly fainter reading (below 0.8 of the other):',len(q),'faint one first:',sum(a<b for a,b in q),'| pairs 10 to 100 s apart only:',len([1 for j in i if d[j]>10 and min(y[j],y[j+1])<.8*max(y[j],y[j+1])]))
