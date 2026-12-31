from c import *; import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from scipy.spatial import cKDTree
z=np.load('s9/lc.npz'); d=load('s9/g.csv'); s=z['source_id']; o=np.argsort(s,kind='stable'); cut=np.flatnonzero(np.diff(s[o]))+1; L={str(s[i[0]]):i for i in np.split(o,cut)}
x=(d['ra']-59.7401)*np.cos(np.radians(36.7843))*3600; y=(d['dec']-36.7843)*3600; nn=cKDTree(np.c_[x,y]).query(np.c_[x,y],k=2)[0][:,1]
S=[]
for j,i in enumerate(d['source_id']):
    if i not in L or d['ruwe'][j]>=1.4 or nn[j]<.5: continue
    q=L[i]; t,g,b,r,e=[z[k][q] for k in('g_obs_time','g_flux','bp_flux','rp_flux','bp_flux_error')]; k=np.isfinite(g)&np.isfinite(b)&np.isfinite(r)&(b>0)&(r>0)&(g>0)
    if k.sum()<20: continue
    c=-2.5*np.log10(b[k]/r[k]); G=-2.5*np.log10(g[k]/np.median(g[k])); w=lambda v:1.4826*np.median(abs(v-np.median(v))); S.append((j,k.sum(),w(c),w(G),np.median(e[k]/b[k])*1.086,np.corrcoef(c,G)[0,1],np.ptp(np.percentile(c,[3,97])),np.ptp(np.percentile(G,[3,97])),nn[j]))
S=np.array(S); J=S[:,0].astype(int); Gm=d['phot_g_mean_mag'][J]; ex=np.array([np.median(S[abs(Gm-m)<.4,2]) for m in Gm]); eg=np.array([np.median(S[abs(Gm-m)<.4,3]) for m in Gm]); print('curves',len(S))
def row(k): j=J[k]; print(d['source_id'][j],'%.5f %.5f G %.2f c %.2f plx %.2f n %d colour wobble %.3f x%.1f G wobble %.4f x%.1f corr %.2f nn %.1f'%(d['ra'][j],d['dec'][j],Gm[k],d['bp_rp'][j],d['parallax'][j],S[k,1],S[k,2],S[k,2]/ex[k],S[k,3],S[k,3]/eg[k],S[k,5],nn[j]))
A=[k for k in np.argsort(-S[:,2]/ex) if S[k,8]>4 and Gm[k]<19][:12]; B=[k for k in np.argsort(-S[:,3]/eg) if Gm[k]<19.5][:9]; print('colour'); [row(k) for k in A]; print('brightness'); [row(k) for k in B]
ids=[l.strip() for l in open('s9/ids')]; idx={d['source_id'][j]:k for k,j in enumerate(J)}; Cc=[idx[i] for i in ids[:9] if i in idx]
def gal(P,out,nc=6):
    fig,a=plt.subplots(-(-len(P)//nc)*2,nc,figsize=(24,3*2*-(-len(P)//nc)),squeeze=False)
    for n,k in enumerate(P):
        i=L[d['source_id'][J[k]]]; t=z['g_obs_time'][i]; g=z['g_flux'][i]; a1=a[n//nc*2,n%nc]; a2=a[n//nc*2+1,n%nc]; v=-2.5*np.log10(g/np.nanmedian(g)); c=-2.5*np.log10(z['bp_flux'][i]/z['rp_flux'][i])
        a1.plot(t,v,'k.',ms=3); a1.invert_yaxis(); a1.set_title(d['source_id'][J[k]]+' G%.1f c%.1f'%(Gm[k],d['bp_rp'][J[k]]),fontsize=8); a2.plot(t,c,'r.',ms=3)
        for aa,q in((a1,v),(a2,c)):
            q=q[np.isfinite(q)]; l,h=np.percentile(q,[2,98]); p=max(.02,(h-l)*.4); aa.set_ylim(*((h+p,l-p) if aa is a1 else (l-p,h+p)))
    plt.tight_layout(); plt.savefig(out,dpi=48)
gal(Cc+A[:9],'s9/lc1.png'); gal(B,'s9/lc2.png'); gal([idx[i] for i in ids[12:] if i in idx],'s9/lc3.png',10)
