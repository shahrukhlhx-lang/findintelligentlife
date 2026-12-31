# f_two.py : the two single-colour marks: fine picture, light per colour, length and direction. The green streak was found by eye; its middle is measured here.
import io,numpy as np; from fetch import get,H; from PIL import Image; from scipy.ndimage import gaussian_filter,label
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
fig,ax=plt.subplots(2,4,figsize=(24,12.5)); px=.262; n=160; h=(n-1)/2
for a,(nm,ra,de,c) in zip(ax,(('blue',161.06386,-31.03016,2),('green',160.9385,-30.9625,1))):
    P=np.asarray(Image.open(io.BytesIO(get('https://www.legacysurvey.org/viewer/jpeg-cutout',f'raw/two_{nm}.jpg','Legacy Survey DR10',dict(ra=ra,dec=de,layer='ls-dr10',pixscale=px,size=n))))).astype(float); e=[h*px,-h*px,-h*px,h*px]
    a[0].imshow(P.astype('uint8'),extent=e); a[0].set_title(f'shot 25 {nm} {ra} {de}')
    for q,t in zip(range(3),('z','r','g')): a[q+1].imshow(P[:,:,q],extent=e,cmap='gray'); a[q+1].set_title(t+' only')
    [x.set_xlabel('arcsec, east left') for x in a]; o=[q for q in range(3) if q!=c]; S=gaussian_filter(P-np.median(P,(0,1)),(1.5,1.5,0) if nm=='blue' else (.8,.8,0)); s=[1.4826*np.median(abs(S[:,:,q]-np.median(S[:,:,q]))) for q in range(3)]; E=S[:,:,c]-np.maximum(S[:,:,o[0]],S[:,:,o[1]]); M=E>(5 if nm=='blue' else 4)*s[c]; L,k=label(M,np.ones((3,3))); y,x=np.mgrid[:n,:n]; best=max(range(1,k+1),key=lambda i:E[L==i].sum()*(np.hypot(x[L==i].mean()-h,y[L==i].mean()-h)<60)); m=L==best; w=E[m]; u,v=(h-(x[m]*w).sum()/w.sum())*px,(h-(y[m]*w).sum()/w.sum())*px; C=np.cov(np.vstack([(h-x[m])*px,(h-y[m])*px]),aweights=w); val,vec=np.linalg.eigh(C); pa=np.degrees(np.arctan2(vec[0,1],vec[1,1]))%180
    d=de+v/3600; r=ra+u/3600/np.cos(np.radians(d)); rot=(h-x[m])*px*vec[0,1]+(h-y[m])*px*vec[1,1]; wid=(h-x[m])*px*vec[1,1]-(h-y[m])*px*vec[0,1]
    print(f'{nm}: middle {r:.5f} {d:.5f}, {m.sum()} pixels, length {np.ptp(rot):.1f}" width {np.ptp(wid):.1f}", direction {pa:.0f} deg from north to east; light over noise in g, r, z:',[round(float(S[:,:,q][m].mean()/s[q]),1) for q in (2,1,0)])
plt.tight_layout(); plt.savefig(H/'pic_two.png',dpi=50)
