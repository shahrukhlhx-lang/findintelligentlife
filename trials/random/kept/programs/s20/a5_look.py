# a5_look.py : RACS low and mid pictures: whole field, 14 places, 30 random places (seed 20), 4 arcmin each; also blobs in the pictures that are in no list
import numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from astropy.io import fits; from astropy.wcs import WCS; from scipy.ndimage import maximum_filter,gaussian_filter; from a4_shapes import G,RA,DE,cd
I={}
for l in('low','mid'):
    h=fits.open(f'raw/racs_{l}.fits')[0]; im=h.data.astype(float)*1000; s=1.4826*np.median(abs(im-np.median(im))); I[l]=(im,s,WCS(h.header)); print(l,'noise %.3f mJy/beam'%s,'lowest %.1f highest %.1f noise'%(im.min()/s,im.max()/s))
f,a=plt.subplots(1,2,figsize=(26,13))
for ax,l in zip(a,I):
    im,s,w=I[l]; ax.imshow(im,origin='lower',cmap='gray_r',vmin=-3*s,vmax=9*s,extent=[792,-792,-792,792]); ax.set_title(f'RACS {l}: whole circle, noise {s:.2f} mJy'); ax.set_xlabel('arcsec (east left)'); ax.set_ylabel('arcsec')
    for i,g in enumerate(G): x,y=(g[0]['ra']-RA)*cd*3600,(g[0]['dec']-DE)*3600; ax.plot(x,y,'ro',mfc='none',ms=16); ax.text(x-22,y+18,str(i),color='r')
    m=(im==maximum_filter(im,9))&(im>4.5*s)
    for yy,xx in np.argwhere(m):
        r,d=w.all_pix2world(xx,yy,0); X,Y=(r-RA)*cd*3600,(d-DE)*3600
        if np.hypot(X,Y)<720 and min(np.hypot((r-g[0]['ra'])*cd,d-g[0]['dec'])*3600 for g in G)>20: ax.plot(X,Y,'bs',mfc='none',ms=14); print(l,'blob in no list %.5f %.5f %.2f mJy %.1f noise'%(r,d,im[yy,xx],im[yy,xx]/s))
plt.tight_layout(); plt.savefig('a5_field.png',dpi=55)
q=np.random.default_rng(20); rn=[]
while len(rn)<30:
    x,y=q.uniform(-720,720,2)
    if np.hypot(x,y)<720: rn.append((RA+x/3600/cd,DE+y/3600))
def sheet(L,out,k=40):
    n=-(-len(L)//4); f,a=plt.subplots(n,8,figsize=(26,3.4*n),squeeze=False); [x.axis('off') for x in a.flat]; a=a.reshape(-1,2)
    for (r,d,t),A in zip(L,a):
        for ax,l in zip(A,I):
            im,s,w=I[l]; x,y=w.all_world2pix(r,d,0); ax.axis('on'); ax.imshow(im,origin='lower',cmap='gray_r',vmin=-3*s,vmax=12*s,extent=[(x+.5)*3,-(im.shape[1]-.5-x)*3,-(y+.5)*3,(im.shape[0]-.5-y)*3]); ax.contour(-(np.arange(im.shape[1])-x)*3,(np.arange(im.shape[0])-y)*3,im,levels=[4*s,8*s,16*s,32*s],colors='r',linewidths=.6); ax.set_xlim(120,-120); ax.set_ylim(-120,120); ax.set_title(f'{t} {r:.4f} {d:.4f} RACS {l}',fontsize=7); ax.tick_params(labelsize=6); ax.set_xlabel('arcsec (east left)',fontsize=6)
    plt.tight_layout(); plt.savefig(out,dpi=48)
sheet([(g[0]['ra'],g[0]['dec'],f'place {i}') for i,g in enumerate(G)],'a5_places.png'); sheet([(r,d,'random') for r,d in rn],'a5_random.png')
