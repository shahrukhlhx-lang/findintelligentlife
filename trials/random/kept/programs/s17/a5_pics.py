# a5_pics.py passing|motion|random : ZTF pictures (60 arcsec cut out of the original exposure at IRSA) of the picked objects; passing points: the exposure with the point, and the next one without; others: first and last exposure
import sys,json,io,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from astropy.io import fits; from astropy.wcs import WCS; from net import *
E=json.load(open('epochs.json')); P=json.load(open('pick.json')); w=sys.argv[1]
if w=='passing': L=[(r,d,f'r {m:.2f}',k[0],(k[0]+1)%12) for _,r,d,m,k,*x in json.load(open('passing.json'))[:14]]+[(q[0],q[1],f'r {q[2]:.2f}',q[3][0],(q[3][0]+1)%12) for q in P['passing'][:5]]
elif w=='motion': L=[(float(q['ra']),float(q['dec']),'r %.1f'%q['r'],0,11) for q in P['motion']+P['diff'][:3]+P['bright'][:4]]
else: L=[(float(q['ra']),float(q['dec']),'r %.1f'%q['r'],0,11) for q in P['random']]
nc=4; n=-(-len(L)//nc); f,a=plt.subplots(n,2*nc,figsize=(24,3.2*n),squeeze=False); [x.axis('off') for x in a.flat]; a=a.reshape(-1,2)
for (r,d,t,k1,k2),A in zip(L,a):
    for k,ax in zip((k1,k2),A):
        u=E[k]['url'].replace('psfcat.fits','sciimg.fits'); fn=f'raw/pic/{r:.5f}_{d:.5f}_{k}.fits'
        if not (HERE/fn).exists(): time.sleep(.7)
        b=get(u,{'center':f'{r},{d}','size':'60arcsec','gzip':'false'},fn,'ZTF, public today','cut-out')
        if not b: ax.set_title('no picture'); continue
        h=fits.open(io.BytesIO(b))[0]; im=h.data.astype(float); W=WCS(h.header); x0,y0=W.all_world2pix(r,d,0); s=1.012; m=np.nanmedian(im); q=1.4826*np.nanmedian(abs(im-m)); ax.axis('on')
        ax.imshow(im,cmap='gray_r',origin='lower',extent=[-(x0+.5)*s,(im.shape[1]-.5-x0)*s,-(y0+.5)*s,(im.shape[0]-.5-y0)*s],vmin=m-2*q,vmax=m+12*q); ax.plot(0,0,'ro',mfc='none',ms=14,mew=.8); ax.set_title(f'{r:.4f} {d:.4f} {t}, exp {k} {E[k]["file"][8:16]}',fontsize=7); ax.tick_params(labelsize=6); ax.set_xlabel('arcsec on the camera',fontsize=6)
plt.tight_layout(); plt.savefig(f'a5_{w}.png',dpi=55); print(w,len(L),'MB',total())
