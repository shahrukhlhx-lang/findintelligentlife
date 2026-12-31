# a2_motion.py : motion of each star against its 30 neighbours of like brightness; speeds; pairs; seed 16. Makes a2_motion.png and a2.csv
import csv,numpy as np; from scipy.spatial import cKDTree; import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
R=list(csv.DictReader(open('raw/gaia_dr4.csv'))); F=lambda c:np.array([float(r[c]) if r[c] not in('','None') else np.nan for r in R])
ra,de,plx,ep,pa,ea,pd,ed,ru,G,c=[F(k) for k in 'ra dec parallax parallax_error pmra pmra_error pmdec pmdec_error ruwe phot_g_mean_mag bp_rp'.split()]; sid=np.array([r['source_id'] for r in R])
RA,DE=180.2996,-32.8667; x=(ra-RA)*np.cos(np.radians(DE))*3600; y=(de-DE)*3600; nn=cKDTree(np.c_[x,y]).query(np.c_[x,y],k=2)[0][:,1]
has=np.isfinite(pa); ok=has&(ru<1.4)&(nn>.5)&np.isfinite(G); print('sources',len(R),'with motion',has.sum(),'kept',ok.sum(),'thrown RUWE',(has&~(ru<1.4)).sum(),'thrown neighbour',(has&(nn<=.5)).sum())
K=np.flatnonzero(ok); S=np.full(len(R),np.nan); mx=S.copy();my=S.copy()
for i in K:
    j=K[(abs(G[K]-G[i])<1.5)&(K!=i)]; j=j[np.argsort((x[j]-x[i])**2+(y[j]-y[i])**2)[:30]]
    if len(j)<15: continue
    a,b=np.median(pa[j]),np.median(pd[j]); sa,sb=1.4826*np.median(abs(pa[j]-a)),1.4826*np.median(abs(pd[j]-b)); mx[i],my[i]=a,b; S[i]=np.hypot((pa[i]-a)/np.hypot(sa,ea[i]),(pd[i]-b)/np.hypot(sb,ed[i]))
pm=np.hypot(pa,pd); v=np.where(plx/ep>5,4.74*pm/plx,np.nan); ev=v*np.hypot(ep/plx,ea/pm); M=G+5*np.log10(np.where(plx>0,plx,np.nan)/100)
def row(i): return f'{sid[i]} {ra[i]:.5f} {de[i]:.5f} G {G[i]:.2f} col {c[i]:.2f} plx {plx[i]:.2f}+-{ep[i]:.2f} pm {pa[i]:.1f}+-{ea[i]:.2f} {pd[i]:.1f}+-{ed[i]:.2f} score {S[i]:.1f} v {v[i]:.0f}+-{ev[i]:.0f} M {M[i]:.1f} ruwe {ru[i]:.2f} n {R[i]["phot_g_n_obs"]} {R[i]["phot_variable_flag"]} {R[i]["phot_variable_best_class"]} q {R[i]["classprob_dsc_combmod_quasar"][:5]} g {R[i]["classprob_dsc_combmod_galaxy"][:5]}'
top=[i for i in K[np.argsort(-np.nan_to_num(S[K]))]][:12]; print('EXTREME'); [print(row(i)) for i in top]
fast=[i for i in K if v[i]>200]; print('SPEED>200'); [print(row(i)) for i in sorted(fast,key=lambda i:-v[i])[:12]]
print('PAIRS'); pr=[]
T=cKDTree(np.c_[x[K],y[K]])
for a,b in T.query_pairs(60):
    i,j=K[a],K[b]
    if min(pm[i],pm[j])>15 and np.hypot((pa[i]-pa[j])/np.hypot(ea[i],ea[j]),(pd[i]-pd[j])/np.hypot(ed[i],ed[j]))<3*2**.5 and abs(plx[i]-plx[j])<3*np.hypot(ep[i],ep[j]): pr.append((i,j)); print('sep %.1f'%np.hypot(x[i]-x[j],y[i]-y[j])); print('  ',row(i)); print('  ',row(j))
rn=np.random.default_rng(16).choice(K,30,replace=False); print('RANDOM'); [print(row(i)) for i in rn]
json=__import__('json'); json.dump(dict(top=[int(i) for i in top],fast=[int(i) for i in fast],pairs=[[int(a) for a in q] for q in pr],rand=[int(i) for i in rn]),open('pick.json','w'))
f,a=plt.subplots(1,3,figsize=(27,9)); a[0].plot(pa[ok],pd[ok],'k.',ms=3); a[0].plot(pa[top],pd[top],'ro',mfc='none'); a[0].plot(pa[rn],pd[rn],'b+'); a[0].set_xlabel('motion in RA (mas/yr)'); a[0].set_ylabel('motion in Dec (mas/yr)'); a[0].set_title('Gaia DR4: motion; red 12 extreme, blue + random 30')
q=a[1].quiver(x[ok],y[ok],pa[ok],pd[ok],np.degrees(np.arctan2(pd[ok],pa[ok])),cmap='hsv',scale=1500,width=.0015); a[1].invert_xaxis(); a[1].set_xlabel('RA offset (arcsec, east left)'); a[1].set_ylabel('Dec offset (arcsec)'); a[1].set_title('map of motions, colour = direction')
k=ok&(plx/ep>5); a[2].scatter(c[k],M[k],c=np.clip(v[k],0,300),s=12); a[2].invert_yaxis(); a[2].set_xlabel('BP-RP (mag)'); a[2].set_ylabel('absolute G (mag)'); a[2].set_title('near stars, colour = speed across sky 0-300 km/s'); plt.tight_layout(); plt.savefig('a2_motion.png',dpi=60)
