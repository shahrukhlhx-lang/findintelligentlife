# Plan: pair-conditions-plan.md. Without words: trial on control stars. "--ours": the test, run once.
import sys,pathlib,runpy,io,contextlib,warnings,numpy as np
from astropy.io import fits
from astropy.wcs import WCS
warnings.filterwarnings('ignore')
D=pathlib.Path(__file__).parent; av=sys.argv; sys.argv=['x']
with contextlib.redirect_stdout(io.StringIO()): Q=runpy.run_path(str(D/'pair-ztf-own-test.py'),run_name='x')
sys.argv=av; ecl,season,load,right,clip=[Q[k] for k in('ecl','season','load','right','clip')]; Z=D.parents[1]/'data/candidates/pair/ztfown'
NAMES=['seeing','air mass','sky','x','y']
def cond(P,b):
    o=[]
    for f in P:
        g=next(Z.glob(f'ztf_{f}_*_{b}_*sciimg.fits')); h=fits.open(g)[0]; x,y=WCS(h.header).all_world2pix(139.950981,-15.719165,0)
        o.append([h.header['SEEING'],h.header['AIRMASS'],np.log10(np.nanmedian(h.data)),float(x)-h.header['CRPIX1'],float(y)-h.header['CRPIX2']])
    return np.array(o,float)
def fit(t,y,C,with_c):
    s=season(t); w=np.zeros(len(t))
    for u in np.unique(s): w[s==u]=1/(s==u).sum()
    A=np.c_[np.ones(len(t)),(t-58500)/365.25]; 
    if with_c: A=np.c_[A,(C-C.mean(0))/C.std(0)]
    q=np.sqrt(w); return np.linalg.lstsq(A*q[:,None],y*q,rcond=None)[0][1]*6
def both(t,y,C):
    s=season(t); k=np.isfinite(y)&(s>=2018)&(s<=2024); t,y,C,s=t[k],y[k],C[k],s[k]; U=np.unique(s)
    if len(U)<7: return None
    f=lambda m: np.array([fit(t[m],y[m],C[m],0),fit(t[m],y[m],C[m],1)]); a=f(s>0); J=np.array([f(s!=u) for u in U]); J=np.c_[J,J[:,1]-J[:,0]]; n=len(U); e=np.sqrt((n-1)/n*((J-J.mean(0))**2).sum(0)); return a[0],e[0],a[1],e[1],a[1]-a[0],e[2],len(t)
ok=[]
for b in('zg','zr'):
    P,t,W,me,ctrl,ns,n=right(b,'m15'); C=cond(P,b); o=~ecl(t); s=season(t); k=o&(s>=2018)&(s<=2024)
    print('\n##',b,'pictures',len(P),'| link of each condition with the date:',{a:round(float(np.corrcoef(t[k],C[k,i])[0,1]),2) for i,a in enumerate(NAMES)}); print('   seasons, middle of seeing, air mass, sky, x, y:'); [print('  ',int(u),np.round(np.median(C[k&(s==u)],0),2)) for u in np.unique(s[k])]
    tt,MM=load(b); q=MM[:,1:]-np.nanmedian(MM[:,1:],0); z=np.nanmedian(q,1); ix=np.array([np.argmin(abs(tt-x)) for x in t]); good=abs(tt[ix]-t)<.001
    for name,stars in (('own',[W[:,j] for j in ctrl]),('lists',[np.where(good,(MM[:,j]-z)[ix],np.nan) for j in range(1,MM.shape[1])])):
        for plant in (0,.1):
            R=[r for r in (both(t,clip(t,y+plant*(t-58500)/365.25/6)[0],C) for y in stars) if r]; A=np.array(R); print(f'   {name}: control stars {len(A)}, added {plant}: change without conditions {np.median(A[:,0]):+.3f}, with {np.median(A[:,2]):+.3f}, mean with {A[:,2].mean():+.3f}, spread with {1.4826*np.median(abs(A[:,2]-np.median(A[:,2]))):.3f}, largest with {np.sort(abs(A[:,2]))[::-1][:4].round(3)}'); 
            if plant==0: base=A
        if '--ours' in sys.argv:
            y=W[:,me] if name=='own' else np.where(good,(MM[:,0]-z)[ix],np.nan); r=both(t[o],clip(t[o],y[o])[0],C[o]); print(f'   OURS {name}: without {r[0]:.3f} +- {r[1]:.3f}; with conditions {r[2]:.3f} +- {r[3]:.3f} ({r[2]/r[3]:.1f} errors); difference {r[4]:+.3f} +- {r[5]:.3f}; nights {r[6]}; control stars as much {int((abs(base[:,2])>=r[2]).sum())} of {len(base)}')
            if name=='own': ok.append(r[2]>5*r[3] and abs(r[4])<3*r[5] and abs(r[4])<.03)
if ok: print('\nANSWER:','HOLDS' if all(ok) else 'OPEN')
