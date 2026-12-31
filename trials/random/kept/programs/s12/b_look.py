# b_look.py : shot 12 pictures: the field in 16 pieces, the Fourier picture, the 20 most regular rows, 30 stars by chance (seed 12)
import sys,csv; sys.path[:0]=['..','../s11']; from hips import *; from c import load; import numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
R,D=334.1274,64.8894; im=Image.open('field_ps1.jpg').convert('RGB'); a=np.asarray(im)
for q in range(4):
    fig,ax=plt.subplots(2,2,figsize=(16,16)); i0,j0=q//2*2,q%2*2
    for i in range(2):
        for j in range(2):
            u,v=i0+i,j0+j; e=((1440-720*v)*.5,(1440-720*v-720)*.5,(1440-720*u-720)*.5,(1440-720*u)*.5); ax[i,j].imshow(a[720*u:720*u+720,720*v:720*v+720],extent=e); ax[i,j].set_title(f'piece {u*4+v+1}'); ax[i,j].set(xlabel='arcsec east of the centre',ylabel='arcsec north')
    fig.suptitle('Shot 12: Pan-STARRS DR1 i,r,g around 334.1274 +64.8894'); plt.tight_layout(); plt.savefig(f'pieces_{q+1}.png',dpi=80); plt.close()
g=a[...,0].astype(float); g=np.minimum(g,np.percentile(g,97)); g-=g.mean(); w=np.hanning(2880); P=np.log(abs(np.fft.fftshift(np.fft.fft2(g*w[:,None]*w[None])))**2+1); f=P[1440-720:1440+720,1440-720:1440+720]
plt.figure(figsize=(9,9)); plt.imshow(f,cmap='gray',vmin=np.percentile(f,2),vmax=np.percentile(f,99.9),extent=(-.5,.5,-.5,.5)); plt.xlabel('waves per arcsecond, east-west'); plt.ylabel('waves per arcsecond, north-south'); plt.title('Shot 12: Fourier picture of the red channel (i filter)'); plt.savefig('fourier.png',dpi=75); plt.close()
L=[r for r in csv.DictReader(open('rows.csv'))]; S=[r for r in L if r['kind'] in('seven','six')][:8]; S+=[r for r in L if r['kind']=='five'][:8]; S+=[r for r in L if r['kind'].startswith('four')]; S=S[:20]
fig,ax=plt.subplots(4,5,figsize=(20,16.5))
for r,b in zip(S,ax.flat):
    s=[tuple(map(float,q.split('/'))) for q in r['stars'].split()]; h=max(20,float(r['step_arcsec'])*(len(s)-1)*.62); x,y=xy(R,D,float(r['ra']),float(r['dec'])); k=int(h/.5); b.imshow(np.asarray(im.crop((int(x)-k,int(y)-k,int(x)+k,int(y)+k))),extent=(h,-h,-h,h))
    for t in s: X,Y=xy(R,D,t[0],t[1]); b.plot(-(X-int(x))*.5,-(Y-int(y))*.5,'yo',mfc='none',ms=12)
    b.set_title(f"{r['kind']} {r['ra']} {r['dec']} step {r['step_arcsec']}\" miss {r['worst_miss_arcsec']}\"",fontsize=8)
fig.suptitle('Shot 12: the most regular rows (arcsec, north up, east left)'); plt.tight_layout(); plt.savefig('rows.png',dpi=65); plt.close()
p=load('ps1.csv'); w=np.flatnonzero((np.hypot((p['RAJ2000']-R)*np.cos(np.radians(D)),p['DEJ2000']-D)<.2)&(p['imag']<20)&(p['Ni']>=3)); C=np.random.default_rng(12).choice(w,30,replace=False)
fig,ax=plt.subplots(3,10,figsize=(22,7.4))
for c,b in zip(C,ax.flat): x,y=xy(R,D,p['RAJ2000'][c],p['DEJ2000'][c]); b.imshow(np.asarray(im.crop((int(x)-30,int(y)-30,int(x)+30,int(y)+30))),extent=(15,-15,-15,15)); b.set_title('%.4f %.4f i %.1f'%(p['RAJ2000'][c],p['DEJ2000'][c],p['imag'][c]),fontsize=7)
fig.suptitle('Shot 12: 30 objects by chance, seed 12 (arcsec, north up, east left)'); plt.tight_layout(); plt.savefig('chance.png',dpi=65)
