# c_odd.py : shot 12: exact step and place of the repeating pattern; needle and trio close up with positions and sizes
import sys; sys.path[:0]=['..','../s11']; from hips import *; from c import load; import numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from scipy import ndimage as nd
R,D=334.1274,64.8894; im=Image.open('field_ps1.jpg').convert('RGB'); A=np.asarray(im).astype(float); N=2880
def place(X,Y): dy=(N/2-Y)*.5; dx=(N/2-X)*.5; de=D+dy/3600; return R+dx/3600/np.cos(np.radians(de)),de
fig,ax=plt.subplots(1,3,figsize=(21,7))
for ch,nm in enumerate('irg'):
    g=A[...,ch].copy(); g=np.minimum(g,np.percentile(g,97)); g-=g.mean(); w=np.hanning(N); F=np.fft.fftshift(abs(np.fft.fft2(g*w[:,None]*w[None]))**2); f=np.arange(-N//2,N//2)/(N*.5); U,V=np.meshgrid(f,f); q=np.hypot(U,V); loc=nd.uniform_filter(F,41); S=nd.uniform_filter(F,3)/loc; S[(q<.15)|(U<0)|(q>.95)]=0
    o=np.argsort(-S.ravel())[:400]; got=[]
    for i in o:
        a,b=U.ravel()[i],V.ravel()[i]
        if all(np.hypot(a-c,b-d)>.02 for c,d,_ in got): got.append((a,b,S.ravel()[i]))
        if len(got)>=5: break
    print(nm,[('%.4f'%a,'%.4f'%-b,'step %.3f"'%(1/np.hypot(a,b)),'strength %.1f'%s) for a,b,s in got])
    a,b=got[0][:2] if nm!='i' else min(got,key=lambda t:abs(abs(t[0])-.31)+abs(abs(t[1])-.38))[:2]
    y,x=np.indices((N,N))*.5; z=g*np.exp(-2j*np.pi*(a*x+b*y)); m=abs(nd.gaussian_filter(z.real,12)+1j*nd.gaussian_filter(z.imag,12)); ax[ch].imshow(m[::4,::4],extent=(720,-720,-720,720),cmap='magma'); ax[ch].set(title=f'{nm}: strength of the wave with step {1/np.hypot(a,b):.3f} arcsec',xlabel='arcsec east',ylabel='arcsec north')
    if nm=='i': Y,X=np.unravel_index(np.argmax(m),m.shape); pk=(X,Y); print('i pattern strongest at',place(X,Y),'arcsec east/north',(N/2-X)*.5,(N/2-Y)*.5,'value',m[Y,X],'middle',np.median(m))
plt.tight_layout(); plt.savefig('pattern_map.png',dpi=55)
fig,ax=plt.subplots(1,4,figsize=(24,6.5)); X,Y=pk; k=60; c=A[max(0,Y-k):Y+k,max(0,X-k):X+k,0]; ax[0].imshow(c,cmap='gray',vmax=np.percentile(c,97),extent=(k/2,-k/2,-k/2,k/2)); ax[0].set_title('pattern, i filter, %.4f %+.4f'%place(X,Y))
for a,(e,n,t,k) in zip(ax[1:],((-178,-172,'needle',50),(-594,100,'three stars',40),(450,-690,'straight lines by the bright star',220))):
    X,Y=int(N/2-e/.5),int(N/2-n/.5); a.imshow(np.asarray(im.crop((X-k,Y-k,X+k,Y+k))),extent=(k/2,-k/2,-k/2,k/2)); a.set_title('%s %.5f %+.5f'%(t,*place(X,Y)))
[a.set(xlabel='arcsec east',ylabel='arcsec north') for a in ax]; plt.tight_layout(); plt.savefig('odd.png',dpi=60)
X,Y=N//2+356,N//2+344; k=26; g=A[Y-k:Y+k,X-k:X+k].sum(2); g=g-np.median(g); m=g>.25*g[k-8:k+8,k-8:k+8].max(); l,_=nd.label(m); l=l==l[k-4:k+5,k-4:k+5].max(); y,x=np.nonzero(l); w=g[l]; cy,cx=(y*w).sum()/w.sum(),(x*w).sum()/w.sum(); C=np.cov(np.c_[x,y].T,aweights=w); ev,vec=np.linalg.eigh(C); print('needle centre',place(X-k+cx,Y-k+cy),'length x width at a quarter of the peak, arcsec %.1f x %.1f'%tuple(np.sqrt(ev[::-1])*4*.5),'direction from north to east %.0f'%((np.degrees(np.arctan2(-vec[0,1],-vec[1,1])))%180))
p=load('ps1.csv'); 
for e,n,r in ((-594,100,12),(-178,-172,9)):
    x=(p['RAJ2000']-R)*np.cos(np.radians(p['DEJ2000']))*3600-e; y=(p['DEJ2000']-D)*3600-n
    for i in np.flatnonzero(np.hypot(x,y)<r): print(e,n,'%.5f %.5f'%(p['RAJ2000'][i],p['DEJ2000'][i]),'off %.1f %.1f'%(x[i],y[i]),[round(float(p[c][i]),2) for c in('gmag','rmag','imag','zmag','ymag')],'n i',p['Ni'][i])
