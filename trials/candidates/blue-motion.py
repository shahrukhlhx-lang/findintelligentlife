# step 2c: motion without Gaia's own measurement of the star. (1) plates 1975 to 1992 (SuperCOSMOS scans), (2) single DECam positions of 2017 to 2019 (NSC DR2).
# Tied to Gaia stars around it, each moved to the date of the plate with its Gaia motion. The star itself is never in the fit.
import csv,pathlib,glob,sys,numpy as np; from astropy.io import fits; from astropy.wcs import WCS; from scipy.optimize import least_squares; import warnings; warnings.filterwarnings('ignore')
R=pathlib.Path(__file__).resolve().parents[2]/'data/candidates/blue/raw'; f=lambda x:float(x) if x else np.nan; I='5948368081061985536'
L=[x for x in csv.DictReader(open(R/'gaia3_field_irsa.csv'))]; ra,de,pr,pd,G,bp=[np.array([f(x[k]) for x in L]) for k in('ra','dec','pmra','pmdec','phot_g_mean_mag','bp_rp')]; ids=np.array([x['source_id'] for x in L]); s=np.flatnonzero(ids==I)[0]; cd=np.cos(np.radians(de[s]))
X=(ra-ra[s])*np.cos(np.radians(de[s]))*3600; Y=(de-de[s])*3600; sep=np.hypot(X[:,None]-X,Y[:,None]-Y); np.fill_diagonal(sep,99)
def psf(im,x,y,h,w0,free=True): # elliptical no; round gaussian + plane
    i,j=int(round(x)),int(round(y)); 
    if i<h or j<h or i>=im.shape[1]-h or j>=im.shape[0]-h: return None
    c=im[j-h:j+h+1,i-h:i+h+1].astype(float); yy,xx=np.mgrid[-h:h+1,-h:h+1]; b=np.percentile(c,20)
    fn=lambda p:(p[0]*np.exp(-((xx-p[1])**2+(yy-p[2])**2)/2/p[3]**2)+p[4]+p[5]*xx+p[6]*yy-c).ravel()
    try: q=least_squares(fn,[max(c[h-1:h+2,h-1:h+2].mean()-b,1),x-i,y-j,w0,b,0,0],loss='soft_l1',f_scale=max(np.std(c)*.1,1),max_nfev=60)
    except Exception: return None
    return i+q.x[1],j+q.x[2],abs(q.x[3]),q.x[0]
out=[]
for p in 'JERI':
    fn=glob.glob(str(R/f'scos_{p}.fits*'))
    if not fn: continue
    hd=fits.open(fn[0])[0]; h=hd.header; im=hd.data.astype(float); ep=h.get('EPOCH') or h.get('DATE-OBS'); 
    if p==sys.argv[-1]: print(repr(h))
    try: t=float(ep)
    except Exception: t=np.nan
    d=str(h.get('DATE-OBS','')); print('\nplate',p,'epoch',ep,'date',d,'shape',im.shape,'range',np.percentile(im,[1,50,99]))
    if not (1950<t<2005):
        import re; m=re.match(r'(\d{4})-(\d\d)-(\d\d)',d) or None; m2=re.match(r'(\d\d)/(\d\d)/(\d\d)',d); t=int(m[1])+(int(m[2])-.5)/12 if m else 1900+int(m2[3])+(int(m2[2])-.5)/12 if m2 else np.nan
    if np.median(im)>np.percentile(im,99.9)*.5 and np.percentile(im,1)<np.median(im)*.3: im=-im
    for k_ in [k_ for k_ in h if k_.startswith(('AMD','PPO','CNPIX','PLT','OBJCT')) or k_ in('XPIXELSZ','YPIXELSZ','PC001001','PC002002','PC001002','PC002001')]: del h[k_]
    w=WCS(h); px=abs(np.linalg.det(w.pixel_scale_matrix[:2,:2]))**.5*3600; dt=t-2016.
    x0,y0=w.all_world2pix(ra+pr*dt/3.6e6/cd,de+pd*dt/3.6e6,0) if h.get('CTYPE1') else (None,None)
    if x0 is None: print('no wcs'); continue
    iso=(np.array([(sep[k][G<(G[k] if G[k]==G[k] else 21)+2.5]).min(initial=99) for k in range(len(G))])>4.5); use=np.flatnonzero((G>15.8)&(G<19.3)&iso&np.isfinite(pr)&(abs(X)<170)&(abs(Y)<170)&(np.arange(len(G))!=s)); hs=int(round(3.2/px)); w0=1.1/px
    # coarse shift first
    A=[(k,psf(im,x0[k],y0[k],hs,w0)) for k in use]; A=[(k,q) for k,q in A if q and q[3]>0 and .5*w0<q[2]<3*w0]; dx=np.median([q[0]-x0[k] for k,q in A]); dy=np.median([q[1]-y0[k] for k,q in A]); print(f'  {len(use)} isolated Gaia stars, {len(A)} measured, scale {px:.3f}", date {t:.2f}, first shift {dx*px:.2f} {dy*px:.2f}"')
    A=[(k,psf(im,x0[k]+dx,y0[k]+dy,hs,w0)) for k in use]; A=[(k,q) for k,q in A if q and q[3]>0 and .5*w0<q[2]<3*w0]; K=np.array([k for k,_ in A]); P=np.array([q[:2] for _,q in A])
    B=lambda k:np.c_[np.ones(np.size(k)),x0[k]/500,y0[k]/500,(x0[k]/500)**2,(x0[k]*y0[k]/250000),(y0[k]/500)**2]; ok=np.ones(len(K),bool)
    for _ in range(15):
        C=np.linalg.lstsq(B(K[ok]),P[ok]-np.c_[x0[K[ok]],y0[K[ok]]],rcond=None)[0]; r=P-np.c_[x0[K],y0[K]]-B(K)@C; sg=1.4826*np.median(abs(r[ok]),0); ok=(abs(r)<3.5*sg+1e-3).all(1)
    q=psf(im,x0[s]+dx,y0[s]+dy,hs,w0); 
    if not q: print('  star not measured'); continue
    o=np.array(q[:2])-np.array([x0[s],y0[s]])-(B(np.array([s]))@C)[0]; J=w.pixel_scale_matrix[:2,:2]*3600; e=J@o; fa=(G[K]>18.2); sf=1.4826*np.median(abs((r@J.T)[ok&(G[K]>18.0)]),0) if (ok&(G[K]>18)).sum()>8 else sg*px
    # CONTROL (added after the first run, in which plates E and I disagreed): all Gaia stars as strong on this plate as ours (0.6 to 1.6 times), with neighbours like ours allowed (nearest Gaia star 2.8" or more), not used in the fit. Their scatter is the error.
    k2=np.flatnonzero((G>17)&(G<20.6)&np.isfinite(pr)&(abs(X)<170)&(abs(Y)<170)&(np.arange(len(G))!=s)&(np.array([sep[k][:].min() for k in range(len(G))])>2.8)); D=[]
    for k in k2:
        v=psf(im,x0[k]+dx,y0[k]+dy,hs,w0)
        if v and .6*q[3]<v[3]<1.6*q[3]: D.append(J@(np.array(v[:2])-np.array([x0[k],y0[k]])-(B(np.array([k]))@C)[0]))
    D=np.array(D); sf=1.4826*np.median(abs(D-np.median(D,0)),0); far=(np.hypot(*(D/sf).T)>4).mean(); sky=1.4826*np.median(abs(im-np.median(im)))
    pmx,pmy=pr[s]+e[0]/dt*1000,pd[s]+e[1]/dt*1000; ee=sf/abs(dt)*1000; print(f'  {ok.sum()} stars in the fit, scatter {sg*px}; star: height {q[3]:.0f} (sky noise {sky:.0f}), width {q[2]*px:.2f}" (stars {np.median([a[1][2] for a in A])*px:.2f}); offset from Gaia path {e[0]:.2f} {e[1]:.2f}"; {len(D)} equal stars scatter {sf}, wild {far:.0%}; motion {pmx:.1f} +- {ee[0]:.1f}, {pmy:.1f} +- {ee[1]:.1f}; from Gaia {(e[0]/sf[0]):.1f} {(e[1]/sf[1]):.1f} errors, from zero {pmx/ee[0]:.1f} {pmy/ee[1]:.1f}')
    out.append((p,pmx,ee[0],pmy,ee[1]))

# (2) DECam single positions, 2017 to 2019
O={x['id']:x for x in csv.DictReader(open(R/'nsc_near.csv'))}; M=[x for i in range(9) if (R/f'nsc_pos_{i}.csv').exists() for x in csv.DictReader(open(R/f'nsc_pos_{i}.csv'))]; me='171626_12151'; near={}
for k,o in O.items():
    d=np.hypot((ra-f(o['ra']))*cd*3600,(de-f(o['dec']))*3600); j=d.argmin(); near[k]=j if d[j]<.3 and np.isfinite(pr[j]) else None
def series(target,skip):
    T=[]
    for e in sorted({m['exposure'] for m in M}):
        mm=[m for m in M if m['exposure']==e]; t=[m for m in mm if m['objectid']==target]
        if not t: continue
        t=t[0]; dt=(f(t['mjd'])-57388.)/365.25; c=[(near[m['objectid']],m) for m in mm if m['objectid'] not in (target,skip) and near.get(m['objectid']) is not None and G[near[m['objectid']]]<19.3]
        if len(c)<20: continue
        k=np.array([a for a,_ in c]); g=lambda k:np.c_[X[k]+pr[k]*dt/1000,Y[k]+pd[k]*dt/1000]; P=np.array([[(f(m['ra'])-ra[s])*cd*3600,(f(m['dec'])-de[s])*3600] for _,m in c]); b=lambda k:np.c_[np.ones(len(k)),g(k)/60]; r=P-g(k); ok=np.ones(len(k),bool)
        for _ in range(8): C=np.linalg.lstsq(b(k[ok]),r[ok],rcond=None)[0]; z=r-b(k)@C; sg=1.4826*np.median(abs(z[ok]),0); ok=(abs(z)<3.5*sg).all(1)
        j=near[target]; j0=np.array([j]); T.append((dt,*(np.array([(f(t['ra'])-ra[s])*cd*3600,(f(t['dec'])-de[s])*3600])-np.array([X[j],Y[j]])-(b(j0)@C)[0]),f(t['magerr']) if 'magerr' in t else np.nan,ok.sum(),*sg,t['filter']))
    return T
def slope(T):
    t=np.array([a[0] for a in T]); o=[]
    for c in (1,2):
        y=np.array([a[c] for a in T]); ok=np.ones(len(t),bool)
        for _ in range(6): q=np.polyfit(t[ok],y[ok],1); z=y-np.polyval(q,t); sg=max(1.4826*np.median(abs(z[ok])),.004); ok=abs(z)<3.5*sg
        o+=[q[0]*1000,sg/np.sqrt(((t[ok]-t[ok].mean())**2).sum())*1000]
    return o
T=series(me,None); q=slope(T); print(f'\nDECam: {len(T)} pictures {2016+T[0][0]:.1f} to {2016+T[-1][0]:.1f}, stars per fit {np.median([a[4] for a in T]):.0f}; motion {q[0]:.1f} +- {q[1]:.1f}, {q[2]:.1f} +- {q[3]:.1f} (path of Gaia not used)')
c=[k for k in O if k!=me and near[k] is not None and 19.2<G[near[k]]<20.2 and int(O[k]['ndet'])>=24][:60]; c=[k for k in c if len(series(k,me))>=20]; Q=np.array([[a-b for a,b in zip((slope(series(k,me))[::2]),(pr[near[k]],pd[near[k]]))] for k in c]); print('  control,',len(c),'equally bright neighbours: DECam minus Gaia, scatter',1.4826*np.median(abs(Q-np.median(Q,0)),0),'middle',np.median(Q,0))
