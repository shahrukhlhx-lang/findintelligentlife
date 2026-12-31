# j_wave.py : same piece of sky (367 arcsec wide, across pieces 2 and 3) at 0.262, 0.6 and 0.45 arcsec per pixel: does the wave keep its period? And number of exposures per colour at three places
import re,io,numpy as np
from scipy.ndimage import median_filter,gaussian_filter,binary_dilation
from astropy.io import fits
from net import get,total
RA,DE=313.9784,-37.3468; cd=np.cos(np.radians(DE)); g=np.random.default_rng(29)
for px,N in((.262,1400),(.6,612),(.45,816)):
    b=get('https://www.legacysurvey.org/viewer/cutout.fits',f'wide_{px}.fits',release='Legacy Survey DR10, viewer layer ls-dr10',params=dict(ra=round(RA-240/cd/3600,5),dec=round(DE+510/3600,5),layer='ls-dr10',pixscale=px,size=N,bands='g'),bad=lambda b:b[:6]!=b'SIMPLE')
    if not b: continue
    a=np.squeeze(fits.open(io.BytesIO(b))[0].data).astype(float); N=len(a); s=1.48*np.median(abs(a-np.median(a))); m=binary_dilation(gaussian_filter(abs(a-np.median(a)),1.5)>1.5*s,iterations=4)|(a==0)
    for tag,x in(('sky',np.where(m,0,a-np.median(a))),('pure noise',g.normal(size=a.shape)*~m)):
        F=np.fft.fftshift(abs(np.fft.fft2(x*np.outer(np.hanning(N),np.hanning(N))))); l=np.log(F+1e-9); r=l-median_filter(l,15); r/=1.4826*np.median(abs(r-np.median(r))); y,xx=np.mgrid[:N,:N]-N//2; fx,fy=xx/(N*px),y/(N*px); q=np.hypot(fx,fy); ok=(q>6/(N*px))&((y>0)|((y==0)&(xx>0))); o=np.argsort(-np.where(ok,r,-9).ravel())[:3]; near=((abs(fx-.655)<.006)&(abs(fy-.006)<.006))&ok
        print(px,N,tag,'masked %.2f'%m.mean(),'top 3:',[(round(float(r.flat[i]),2),round(float(fx.flat[i]),3),round(float(fy.flat[i]),3)) for i in o],'near the wave: %.2f in %d points'%(r[near].max(),near.sum()))
for t in('empty1','beside1','diamond'):
    s=re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',open(f'raw/exposures_{t}.html').read())); L=re.findall(r'decam (\w) (\d+) (\w+) , ([\d.]+) sec \(x,y ~ (\d+),(\d+)\).*?observed (\d{4}-\d\d-\d\d)',s); print(t,'exposures',{b:sum(l[0]==b for l in L) for b in'grizY'}); [print('   ',*l) for l in L]
print('MB',total()/1e6)
