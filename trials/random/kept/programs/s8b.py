import numpy as np,warnings; warnings.filterwarnings('ignore'); import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from scipy import ndimage as nd; from astropy.wcs import WCS
z=np.load('s8/cube.npz'); O,F,L,T,B=[z[k] for k in 'OFLTB']; O=np.where(F>.2,np.nan,O); n,N=len(T),117
tw=WCS(naxis=2); tw.wcs.ctype=['RA---TAN','DEC--TAN']; tw.wcs.crval=[289.0533,-44.7888]; tw.wcs.crpix=[59,59]; tw.wcs.cdelt=[-6.2/3600,6.2/3600]
rr=np.hypot(*(np.indices((N,N))-58))*6.2/3600<.1
fig,a=plt.subplots(2,3,figsize=(21,14))
for b,ax in zip(range(1,7),a.flat):
    m=np.nanmedian(O[B==b],0); ax.imshow(m,origin='lower',cmap='gray',vmin=np.nanpercentile(m,5),vmax=np.nanpercentile(m,98)); ax.set_title(f'D{b} median of {(B==b).sum()}')
plt.tight_layout(); plt.savefig('s8/med.png',dpi=45)
C=[]
for i in range(n):
    q=(B==B[i]); q[i]=False; w=np.exp(-.5*((L[q]-L[i])/(.03*L[i]))**2)+1e-6; w=np.where(np.isfinite(O[q]),w,0); m=np.nansum(w*np.nan_to_num(O[q]),0)/w.sum(0)
    s=np.isfinite(O[i])&(m>np.nanpercentile(m,90)); k=np.nansum(O[i][s]*m[s])/np.nansum(m[s]**2) if s.sum()>20 else 1
    d=O[i]-k*m; sd=1.4826*np.nanmedian(abs(d-np.nanmedian(d))); src=nd.maximum_filter(m,3)
    sn=d/np.sqrt(sd**2+(.12*np.maximum(src,0))**2); sm=nd.gaussian_filter(np.nan_to_num(sn),.7)
    pk=(sm==nd.maximum_filter(sm,5))&(sm>3.2)
    for y,x in np.argwhere(pk): 
        r,e=tw.wcs_pix2world(x,y,0); nb=np.sum(sn[max(0,y-1):y+2,max(0,x-1):x+2]>2.5); C.append((T[i],B[i],x,y,sm[y,x],nb,float(r),float(e),L[i,y,x]))
C=np.array(C); C=C[C[:,5]>=3]; np.save('s8/cand.npy',C); print('candidates',len(C),'per frame',len(C)/n)
C=C[np.argsort(-C[:,4])]; [print('%.4f D%d x%d y%d s%.1f n%d %.4f %.4f lam %.2f'%tuple(c)) for c in C[:30]]
# links: same visit (within 0.6 d), >=3 frames on a straight line
print('visits',np.unique(np.round(T,0),return_counts=True)); best=[]
for p in C:
    for q in C:
        dt=q[0]-p[0]
        if not .003<dt<3: continue
        v=(q[2:4]-p[2:4])/dt
        if np.hypot(*v)*6.2>4000 or np.hypot(*(q[2:4]-p[2:4]))<1.5: continue
        r=np.hypot(*(C[:,2:4]-p[2:4]-v*(C[:,0:1]-p[0])).T); w=(r<1.2)&(C[:,0]>=p[0]-1)&(C[:,0]<=p[0]+4); k=len(set(np.round(C[w,0],3)))
        if k>=3: best.append((k,tuple(v*6.2),[tuple(np.round(c[[0,1,2,3,4]],2)) for c in C[w]]))
best.sort(key=lambda t:-t[0]); print('tracks',len(best)); [print(b) for b in best[:4]]
