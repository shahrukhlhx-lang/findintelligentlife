# k_exp.py : single exposures: which one carries the wave (g), and what the diamond is in the two i exposures (picture, weight, flag map)
import re,io,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from PIL import Image
from scipy.ndimage import median_filter,gaussian_filter,binary_dilation
from net import get
RA,DE=313.9784,-37.3468; cd=np.cos(np.radians(DE)); ra,de=round(RA-240/cd/3600,5),round(DE+510/3600,5); V='https://www.legacysurvey.org/viewer/'; REL='single DECam exposures, Legacy Survey viewer ls-dr10'
b=get(V+'exposures/','exposures_wave.html',release=REL,params=dict(ra=ra,dec=de,layer='ls-dr10')); s=re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',b.decode())); L=re.findall(r'decam (\w) (\d+) (\w+) , ([\d.]+) sec \(x,y ~ (\d+),(\d+)\).*?observed (\d{4}-\d\d-\d\d)',s); print('exposures at',ra,de,L)
def pan(e,c,ra,de,n,k):
    x=get(f'{V}exposure_panels/ls-dr10/{e}/{c}/',f'exp_{e}_{c}_{k}_{n}.jpg',release=REL,params=dict(ra=ra,dec=de,size=n,kind=k)); return None if not x else np.asarray(Image.open(io.BytesIO(x)).convert('L')).astype(float)
for l in[l for l in L if l[0]=='g']:
    a=pan(l[1],l[2],ra,de,1200,'image')
    if a is None: continue
    H,W=a.shape; md=np.median(a); s=max(1.48*np.median(abs(a-md)),1); m=binary_dilation(gaussian_filter(abs(a-md),1.5)>1.5*s,iterations=4); w=np.outer(np.hanning(H),np.hanning(W)); F=np.fft.fftshift(abs(np.fft.fft2(np.where(m,0,a-md)*w))); q=np.log(F+1e-9); r=q-median_filter(q,15); r/=1.4826*np.median(abs(r-np.median(r))); y,x=np.mgrid[:H,:W]; fy,fx=(y-H//2)/H,(x-W//2)/W; ok=(np.hypot(fx,fy)>.02)&((fy>0)|((fy==0)&(fx>0))); o=np.argsort(-np.where(ok,r,-9).ravel())[:5]
    print(l[1],l[2],l[6],a.shape,'noise in grey steps %.1f'%s,'highest:',[(round(float(r.flat[i]),2),'fx %.4f fy %.4f per pixel, period %.2f pixels'%(fx.flat[i],fy.flat[i],1/np.hypot(fx.flat[i],fy.flat[i]))) for i in o])
fig,A=plt.subplots(2,4,figsize=(15,7.6))
for r,(e,c) in enumerate((('657948','N28'),('659242','N2'))):
    for a,k in zip(A[r],('image','weight','weightedimage','dq')):
        q=pan(e,c,314.1206,-37.3454,150,k); 
        if q is not None: a.imshow(q,cmap='gray')
        a.set_title(f'{e} {c} i: {k}',fontsize=8); a.set_xlabel('camera pixel (0.26 arcsec)',fontsize=7)
fig.suptitle('Shot 29: the diamond in the two single i exposures'); fig.tight_layout(); fig.savefig('diamond_single.png',dpi=70)
