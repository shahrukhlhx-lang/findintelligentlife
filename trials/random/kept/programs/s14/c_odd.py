# c_odd.py : shot 14: size, direction, evenness of the bar, the white disc and the thin arc, measured on the original scan points (not on the regridded picture)
import numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from scipy import ndimage as nd; from astropy.io import fits; from astropy.wcs import WCS; from astropy.coordinates import SkyCoord
def op(v): h=fits.open(f'poss2ukstu_{v}.fits')[0]; return h.data.astype(float),WCS(fits.Header({k:h.header[k] for k in('CTYPE1','CTYPE2','CRPIX1','CRPIX2','CRVAL1','CRVAL2','CD1_1','CD1_2','CD2_1','CD2_2')}))
def at(w,e,n): d=-64.0686+n/3600; return w.wcs_world2pix(132.5070+e/3600/np.cos(np.radians(d)),d,0)
fig,ax=plt.subplots(1,4,figsize=(26,6.6)); R,wr=op('red'); I,wi=op('ir'); s=1.0091
for a,(nm,A,w,e,n,h) in zip(ax,(('bar, red plate 1991',R,wr,-85,352,30),('white disc, infrared plate 1986',I,wi,178,160,40),('thin arc, red plate 1991',R,wr,-183,-570,30))):
    x,y=map(float,at(w,e,n)); x0,y0=int(round(x)),int(round(y)); c=A[y0-h:y0+h+1,x0-h:x0+h+1]; b=np.median(c); sd=1.4826*np.median(abs(c-b)); a.imshow(c,origin='lower',cmap='gray_r',extent=(h*s,-h*s,-h*s,h*s)); m=(c>b+5*sd) if 'disc' not in nm else (nd.gaussian_filter(c,.7)<b-3*sd); l,k=nd.label(m,np.ones((3,3))); q=np.array([np.hypot(*(np.argwhere(l==i)-h).T).min() for i in range(1,k+1)]); 
    g=[i for i in range(1,k+1) if q[i-1]<10]; i=max(g,key=lambda i:(l==i).sum()); yy,xx=np.nonzero(l==i); v=abs(c[l==i]-b); cx,cy=(xx*v).sum()/v.sum(),(yy*v).sum()/v.sum(); ev,ve=np.linalg.eigh(np.cov(np.c_[xx,yy].T)); t=(np.c_[xx,yy]-(cx,cy))@ve[:,1]; u=(np.c_[xx,yy]-(cx,cy))@ve[:,0]; r,d=w.wcs_pix2world(x0-h+cx,y0-h+cy,0); C=SkyCoord(float(r),float(d),unit='deg')
    print(nm,'centre %.5f %.5f'%(r,d),'length %.1f width %.1f arcsec'%((np.ptp(t)+1)*s,(np.ptp(u)+1)*s),'angle to the scan rows %.1f deg'%(np.degrees(np.arctan2(ve[1,1],ve[0,1]))%180),'points',len(xx),'background %.0f noise %.0f peak %.0f'%(b,sd,c[l==i].max()),'ecliptic latitude %.1f'%C.barycentrictrueecliptic.lat.deg)
    if 'disc' not in nm:
        T=np.round(t).astype(int); P=[c[l==i][T==z].max()-b for z in range(T.min(),T.max()+1) if (T==z).any()]; print('   height along it',np.round(P).astype(int)); 
        if 'bar' in nm: ax[3].plot((np.arange(len(P))-len(P)/2)*s,P,'k.-'); ax[3].set(xlabel='arcsec along the bar',ylabel='height above the background (scan units)',title='bar: how even is it?')
    else: Y,X=np.indices(c.shape); rr=np.hypot(X-cx,Y-cy)*s; print('   ring means',[(k,round(float(np.median(c[(rr>=k)&(rr<k+2)])-b))) for k in range(0,34,2)])
    a.set(title=f'{nm}  {r:.5f} {d:.5f}',xlabel='arcsec east',ylabel='arcsec north')
plt.tight_layout(); plt.savefig('odd.png',dpi=55); print(np.unravel_index(np.argmin(I),I.shape),I.min(),(I<np.percentile(I,.001)).sum())
