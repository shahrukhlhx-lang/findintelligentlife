from c import *; import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from scipy.spatial import cKDTree
d=load('s9/g.csv'); x=(d['ra']-59.7401)*np.cos(np.radians(36.7843))*3600; y=(d['dec']-36.7843)*3600
nn=cKDTree(np.c_[x,y]).query(np.c_[x,y],k=2)[0][:,1]
G=d['phot_g_mean_mag']; c=d['bp_rp']; E=d['phot_bp_rp_excess_factor']; ok=(d['ruwe']<1.4)&(nn>.5); print('all',len(G),'ok',ok.sum(),'nearest<4"',(nn<4).sum())
c0=1.154360+.033772*c+.032277*c**2; cs=E-np.where(c<.5,c0,1.162004+.011464*c+.049255*c**2-.005879*c**3)
M=G+5*np.log10(d['parallax']/100); plx=d['parallax']/d['parallax_error']>5
fig,a=plt.subplots(1,4,figsize=(28,8)); a[0].plot(c[ok],G[ok],'k.',ms=3); a[0].invert_yaxis(); a[0].set_title('G vs colour'); k=ok&plx; a[1].scatter(c[k],M[k],s=5,c=d['parallax'][k],vmax=8); a[1].invert_yaxis(); a[1].set_title('abs mag')
a[2].scatter(-x[ok],y[ok],c=c[ok],s=5,cmap='coolwarm',vmin=.8,vmax=2.8); a[2].set_title('map by colour'); a[3].plot(G[ok],cs[ok],'k.',ms=2); a[3].set_ylim(-1,2); a[3].set_title('colour excess'); plt.tight_layout(); plt.savefig('s9/a.png',dpi=48)
def show(t,i):
    print(t)
    for j in i: print(d['source_id'][j],'%.5f %.5f G %.2f c %.2f plx %.2f+-%.2f M %.1f pm %.1f %.1f ruwe %.2f cs %.2f nn %.1f'%(d['ra'][j],d['dec'][j],G[j],c[j],d['parallax'][j],d['parallax_error'][j],M[j],d['pmra'][j],d['pmdec'][j],d['ruwe'][j],cs[j],nn[j]))
I=np.flatnonzero(ok&np.isfinite(c)); show('blue',I[np.argsort(c[I])[:12]]); show('red',I[np.argsort(-c[I])[:12]]); B=I[G[I]<18]; show('blue bright',B[np.argsort(c[B])[:6]]); show('red bright',B[np.argsort(-c[B])[:6]])
B=I[(G[I]<19)&(nn[I]>5)]; show('excess',B[np.argsort(-cs[B])[:8]]); show('below',B[np.argsort(cs[B])[:4]])
W=I[plx[I]&(M[I]>4.5+3.2*np.maximum(c[I],0)+1)]; show('under main seq',W[:20])
