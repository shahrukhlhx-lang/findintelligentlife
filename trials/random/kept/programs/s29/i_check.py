# i_check.py : wave at the camera's own pixel size, inside the noisy strip and beside it; list of exposures; SIMBAD, SkyDex
import io,re,csv,numpy as np
from scipy.ndimage import median_filter,gaussian_filter,binary_dilation
from g_native import g
from net import get
RA,DE=313.9784,-37.3468; cd=np.cos(np.radians(DE))
def fft(a,px,tag):
    N=len(a); s=1.48*np.median(abs(a-np.median(a))); m=binary_dilation(gaussian_filter(abs(a-np.median(a)),1.5)>1.3*s,iterations=5); x=np.where(m,0,a-np.median(a)); F=np.fft.fftshift(abs(np.fft.fft2(x*np.outer(np.hanning(N),np.hanning(N))))); l=np.log(F+1e-9); r=l-median_filter(l,15); sc=1.4826*np.median(abs(r-np.median(r))); r/=sc; y,xx=np.mgrid[:N,:N]-N//2; fx,fy=xx/(N*px),y/(N*px); q=np.hypot(fx,fy); ok=(q>6/(N*px))&(y>=0); i=np.argmax(np.where(ok,r,-9)); near=(abs(fx-.655)<.006)&(abs(fy)<.012)|(abs(fx+.655)<.006)&(abs(fy)<.012); print(f'{tag}: noise {s:.4f}, masked {m.mean():.2f}, highest {r.flat[i]:.2f} at fx {fx.flat[i]:.3f} fy {fy.flat[i]:.3f} (period {1/q.flat[i]:.2f} arcsec); highest near the wave of the first look {r[near].max():.2f}')
for tag,x,y in(('strip A',-154,303),('strip B',-420,303),('beside A',-154,440),('beside B',-420,440)):
    try: d,h=g(f"wave_{tag.replace(' ','_')}.fits",round(RA+x/cd/3600,5),round(DE+y/3600,5),500,'g'); fft(np.squeeze(d),.262,tag)
    except Exception as e: print(tag,'failed',e)
for t,x,y in(('empty1',314.04625,-37.26031),('beside1',314.02,-37.29),('diamond',314.1206,-37.3454)):
    b=get('https://www.legacysurvey.org/viewer/exposures/',f'exposures_{t}.html',release='Legacy Survey viewer, ls-dr10',params=dict(ra=x,dec=y,layer='ls-dr10')); s=re.sub(r'<[^>]+>',' ',b.decode()) if b else ''; print(t,len(b or b''),re.sub(r'\s+',' ',s)[:900])
b=get('https://simbad.cfa.harvard.edu/simbad/sim-tap/sync','simbad.csv',release='SIMBAD, copy at Harvard',params=dict(request='doQuery',lang='adql',format='csv',query=f"SELECT main_id,ra,dec,otype,nbref FROM basic WHERE CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{RA},{DE},0.2))=1")); print('SIMBAD',b.decode()[:1500] if b else 'NOT CHECKED')
h=[np.hypot((float(m[1])-RA)*cd,float(m[2])-DE) for m in re.finditer(r'\\?"ra\\?":(-?[\d.]+),\\?"dec\\?":(-?[\d.]+)',open('skydex_home.html').read())]; print('SkyDex positions',len(h),'within 0.5 deg',sum(x<.5 for x in h))
