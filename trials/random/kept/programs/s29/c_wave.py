# c_wave.py : repeating patterns: 2-D Fourier transform of each piece in g and r (z left out to save download), objects covered; also flat rectangles (missing or different data)
import io,csv,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from astropy.io import fits
from scipy.ndimage import median_filter,gaussian_filter,binary_dilation,uniform_filter,label
from net import get,total
RA,DE=313.9784,-37.3468; cd=np.cos(np.radians(DE)); L=[]; fig,A=plt.subplots(3,6,figsize=(18,9.6)); B=[]
for k in range(9):
    i,j=k%3-1,1-k//3; r,d=RA-i*.1334/cd,DE+j*.1334
    b=get('https://www.legacysurvey.org/viewer/cutout.fits',f'piece{k+1}.fits',release='Legacy Survey DR10, viewer layer ls-dr10',params=dict(ra=round(r,5),dec=round(d,5),layer='ls-dr10',pixscale=.6,size=800,bands='gr'),bad=lambda b:b[:6]!=b'SIMPLE')
    if not b: print(k+1,'not available'); continue
    D=fits.open(io.BytesIO(b))[0].data.astype(float)
    for n,bd in enumerate('gr'):
        a=D[n]; s=1.4826*np.median(abs(a-np.median(a))); z=a==0; nz=uniform_filter(abs(a-uniform_filter(a,5))*(abs(a)<5*s),15); q=np.median(nz)
        for nm,M in(('empty',z),('noise twice as high',nz>1.9*q),('noise half as high',(nz<.5*q)&~z)):
            lb,c=label(uniform_filter(M.astype(float),9)>.6)
            for u in range(1,c+1):
                yy,xx=np.where(lb==u); 
                if len(yy)<1500: continue
                w,h=np.ptp(xx)*.6,np.ptp(yy)*.6; B.append([k+1,bd,nm,round((r-RA)*cd*3600+(399.5-xx.mean())*.6,0),round((d-DE)*3600+(yy.mean()-399.5)*.6,0),round(w,0),round(h,0),round(len(yy)*.36/max(w*h,1),2)])
        m=binary_dilation(gaussian_filter(abs(a-np.median(a)),1.5)>1.6*s,iterations=4)|z; x=np.where(m,0,a-np.median(a)); F=np.fft.fftshift(abs(np.fft.fft2(x*np.outer(np.hanning(800),np.hanning(800))))); lg=np.log(F+1e-9); bg=median_filter(lg,15); rs=lg-bg; sc=1.4826*np.median(abs(rs-np.median(rs))); y_,x_=np.mgrid[-400:400,-400:400]; rr=np.hypot(x_,y_); t=(rs/sc>2.95)&(rr>6)&((y_>0)|((y_==0)&(x_>0)))   # half plane; 2.95 instead of the planned 8: see noise.txt, pure noise reaches only about 2.8 on this scale
        for yy,xx in zip(*np.where(t)): L.append([k+1,bd,int(x_[yy,xx]),int(y_[yy,xx]),round(480/rr[yy,xx],2),round(rs[yy,xx]/sc,1)])
        ax=A.ravel()[2*k+n]; ax.imshow(gaussian_filter(rs,1),origin='lower',cmap='gray_r',vmin=-.3,vmax=1,extent=[-400/480,400/480]*2); ax.set_title(f'piece {k+1} {bd}: max {(rs/sc)[(rr>6)].max():.1f} s, masked {m.mean():.2f}',fontsize=8); ax.set_xlabel('waves per arcsec',fontsize=7)
fig.suptitle('Shot 29: Fourier pictures of the 9 pieces (g and r), objects covered'); fig.tight_layout(rect=(0,0,1,.98)); fig.savefig('waves.png',dpi=60)
W=csv.writer(open('waves.csv','w')); W.writerow('piece band fx fy period_arcsec scatters'.split()); W.writerows(L); W=csv.writer(open('patches.csv','w')); W.writerow('piece band kind east_arcsec north_arcsec width_arcsec height_arcsec filled'.split()); W.writerows(B)
print('sharp points above 2.95:',len(L)); [print(*l) for l in L[:40]]; print('patches',len(B)); [print(*b) for b in B]; print('MB',total()/1e6)
