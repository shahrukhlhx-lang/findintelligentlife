# d_test.py : do my searches find planted things? pure noise in the Fourier search (seed 29), a planted wave, a planted row and ring
import numpy as np
from scipy.ndimage import median_filter
g=np.random.default_rng(29); H=np.outer(np.hanning(800),np.hanning(800)); y,x=np.mgrid[:800,:800]
def top(a):
    F=np.fft.fftshift(abs(np.fft.fft2(a*H))); l=np.log(F+1e-9); r=l-median_filter(l,15); s=1.4826*np.median(abs(r-np.median(r))); yy,xx=np.mgrid[-400:400,-400:400]; return (r/s)[np.hypot(xx,yy)>6].max()
print('pure noise, highest point in 12 pictures:',[round(top(g.normal(size=(800,800))),2) for _ in range(12)])
for A in(.01,.02,.03,.05,.1): print(f'planted wave of {A} x noise per pixel: {top(g.normal(size=(800,800))+A*np.sin(2*np.pi*(x*.11+y*.07))):.2f}')
import re; s=open('b_regular.py').read(); exec(s[:s.index('P=np.c_[x,y]')])
P=np.c_[x,y]; q=np.array([[100+12*i+g.normal(0,.2),-200+7*i+g.normal(0,.2)] for i in range(6)]); Q=np.vstack([P,q]); print('planted row of 6: found rows',[(o[0],round(o[1],2)) for o in rows(Q,np.r_[m,np.full(6,20.)],5)])
t=np.arange(9)*40*np.pi/180; q=np.c_[-300+18*np.cos(t),250+18*np.sin(t)]; print('planted ring of 9: found',[tuple(round(v,1) for v in b) for b in rings(np.vstack([P,q]))])
