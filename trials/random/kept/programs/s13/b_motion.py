# b_motion.py : shot 13, plan: motion against the 50 nearest neighbours, speed where the distance is good, pairs. Writes picked.csv, motion.png
import sys,csv; sys.path[:0]=['..','../s11']; from c import load; import numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from scipy.spatial import cKDTree
R,D=271.2712,-7.8492; g=load('gaia.csv'); x=(g['ra']-R)*np.cos(np.radians(D))*3600; y=(g['dec']-D)*3600; X=np.c_[x,y]; nn=cKDTree(X).query(X,k=2)[0][:,1]; G=g['phot_g_mean_mag']; ok=(g['ruwe']<=1.4)&(nn>.5)&np.isfinite(g['pmra']); I=np.flatnonzero(ok); print('G<19:',len(G),'after rule 1',len(I))
Y=X[I]; V=np.c_[g['pmra'],g['pmdec']][I]; d,j=cKDTree(Y).query(Y,k=51); N=V[j[:,1:]]; m=np.median(N,1); s=1.4826*np.median(abs(N-m[:,None]),1); dv=V-m; z=np.hypot(*(dv/s).T); a=np.hypot(*dv.T); er=np.hypot(g['pmra_error'],g['pmdec_error'])[I]
po=g['parallax'][I]/g['parallax_error'][I]; pm=np.hypot(*V.T); v=np.where(po>5,4.74*pm/g['parallax'][I],np.nan); print('middle motion',np.median(V,0),'spread',np.median(s,0),'distance good',(po>5).sum()); print('beyond 5 spreads',(z>5).sum(),'speed>400',(v>400).sum(),'speed>400 and distance to 20%',((v>400)&(po>5)).sum())
sc=np.full(len(I),np.nan)  # the light table could not be joined: scatter comes later from the light curves themselves
A1=np.argsort(-z)[:20]; A2=np.argsort(-np.nan_to_num(v,nan=-1))[:10]
F=np.flatnonzero(z>5); Q=[]
for p,q in cKDTree(Y[F]).query_pairs(60): 
    if np.hypot(*(V[F[p]]-V[F[q]]))<1: Q+=[(F[p],F[q])]
print('pairs that share an odd motion',len(Q)); w=csv.writer(open('picked.csv','w')); w.writerow('why,source_id,ra,dec,G,bp_rp,pmra,pmdec,pm_err,z,plx,eplx,speed_kms,scatter_ratio,abbe,n_g,flag,cls,rv,nn,ruwe'.split(','))
def row(q,i):
    k=I[i]; w.writerow([q,g['source_id'][k],'%.6f'%g['ra'][k],'%.6f'%g['dec'][k]]+['%.3f'%u for u in(G[k],g['bp_rp'][k],V[i,0],V[i,1],er[i],z[i],g['parallax'][k],g['parallax_error'][k],v[i],sc[i],np.nan,np.nan)]+[g['phot_variable_flag'][k],g['phot_variable_best_class'][k],'%.1f'%g['radial_velocity'][k],'%.2f'%nn[k],'%.2f'%g['ruwe'][k]])
[row('motion',i) for i in A1]; [row('speed',i) for i in A2]; [row('pair',i) for i in dict.fromkeys(sum(Q,()))]; [row('chance',i) for i in np.random.default_rng(13).choice(len(I),30,replace=False)]; w=None
print(open('picked.csv').read()); print([tuple(g['source_id'][I[list(q)]]) for q in Q])
fig,a=plt.subplots(1,2,figsize=(15,7)); a[0].plot(*V.T,'k.',ms=2); a[0].plot(*V[A1].T,'ro',mfc='none',label='largest difference'); a[0].plot(*V[A2].T,'bs',mfc='none',label='fastest'); a[0].legend(); a[0].set(xlabel='motion in right ascension (mas per year)',ylabel='motion in declination (mas per year)',title='Shot 13: Gaia DR4 motions, G below 19'); a[1].semilogy(G[I],v,'k.',ms=3); a[1].set(xlabel='G (mag)',ylabel='speed across the sky (km/s)',title='stars with parallax above 5 errors'); plt.tight_layout(); plt.savefig('motion.png',dpi=70)
