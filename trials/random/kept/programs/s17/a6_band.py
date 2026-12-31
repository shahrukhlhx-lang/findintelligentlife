# a6_band.py : the grey band near 129.669 +34.586 in all 12 exposures, 5 arcmin cut-outs, north up as on the camera; measures its middle, length, height and brightness
import json,io,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from astropy.io import fits; from astropy.wcs import WCS; from scipy.ndimage import median_filter,label; from net import *
E=json.load(open('epochs.json')); r,d=129.669,34.586; f,a=plt.subplots(2,6,figsize=(26,9))
for k,ax in enumerate(a.flat):
    fn=f'raw/pic/band_{k}.fits'; 
    if not (HERE/fn).exists(): time.sleep(.7)
    b=get(E[k]['url'].replace('psfcat.fits','sciimg.fits'),{'center':f'{r},{d}','size':'300arcsec','gzip':'false'},fn,'ZTF, public today','cut-out 5 arcmin')
    h=fits.open(io.BytesIO(b))[0]; im=h.data.astype(float); W=WCS(h.header); x0,y0=W.all_world2pix(r,d,0); s=1.012; m=np.nanmedian(im); q=1.4826*np.nanmedian(abs(im-m)); sm=median_filter(im,9); L,n=label(sm>m+2.0*q/3+1e-9); big=[(int((L==j).sum()),j) for j in range(1,n+1)]; big=[x for x in big if x[0]>250]; t=''
    for c,j in big:
        yy,xx=np.nonzero(L==j); ra,de=W.all_pix2world(xx.mean(),yy.mean(),0); t+=f' [middle {float(ra):.4f} {float(de):+.4f}, camera pixel {xx.mean()+h.header.get("LTV1",0):.0f} {yy.mean():.0f}, {(np.ptp(xx)+1)*s:.0f}x{(np.ptp(yy)+1)*s:.0f} arcsec, {np.median(im[L==j])-m:.1f} counts/pixel over sky, noise {q:.1f}]'
    print(k,E[k]['file'][8:22],'sky %.0f'%m,t or 'nothing wide'); ax.imshow(sm,cmap='gray_r',origin='lower',extent=[-(x0+.5)*s,(im.shape[1]-.5-x0)*s,-(y0+.5)*s,(im.shape[0]-.5-y0)*s],vmin=m-q,vmax=m+2.5*q); ax.set_title(f'exposure {k} {E[k]["file"][8:16]}, smoothed 9 pixels',fontsize=8); ax.set_xlabel('arcsec on the camera',fontsize=7)
plt.tight_layout(); plt.savefig('a6_band.png',dpi=50); print('MB',total())
