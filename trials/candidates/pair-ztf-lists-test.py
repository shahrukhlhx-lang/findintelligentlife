# Question 2 of pair-ztf-own-plan.md from ZTF's ready lists. Without "--ours" only the comparison stars are shown.
import csv,glob,pathlib,runpy,sys,numpy as np
from astropy.io import fits
D=pathlib.Path(__file__).parent; R=D.parents[1]; T_=runpy.run_path(str(D/'pair-trend.py'),run_name='x'); P,T0,PH1,PH2,line=[T_[k] for k in('P','T0','PH1','PH2','line')]
C=[(139.950981,-15.719165)]+[(float(c['ra']),float(c['dec'])) for c in csv.DictReader(open(D/'pair-comparison.csv'))]; J={(x['filefracday'],x['filtercode']):float(x['obsjd'])-2400000.5 for x in csv.DictReader(open(D/'pair-ztf-own-pictures.csv'))}
def ecl(m): ph=((m-T0)/P)%1; d=lambda c:abs((ph-c+.5)%1-.5); return (d(PH1-.016)<.075)|(d(PH2+.0045)<.050)
def load(b):
    t,M=[],[]
    for f in sorted(glob.glob(str(R/'data/candidates/pair/psfcat'/f'*_{b}_psfcat.fits'))):
        h=fits.open(f); a=h[1].data; a=a[a['flags']==0]; z=h[0].header.get('MAGZP') or h[1].header['MAGZP']; v=np.full(len(C),np.nan)
        for i,(r,d) in enumerate(C):
            s=np.hypot((a['ra']-r)*.9626,a['dec']-d)*3600; k=int(np.argmin(s))
            if s[k]<1.5: v[i]=a['mag'][k]+z
        t.append(J[(pathlib.Path(f).name.split('_')[1],b)]); M.append(v)
    return np.array(t),np.array(M)
def season(t): return np.floor((t-58331)/365.25).astype(int)+2018
def vals(t,y): # season middles and errors
    s=season(t); o={}
    for u in np.unique(s):
        k=(s==u)&np.isfinite(y)
        if k.sum()>=5: m=np.median(y[k]); o[int(u)]=(m,np.hypot(1.4826*np.median(abs(y[k]-m))*1.253/np.sqrt(k.sum()),.01),int(k.sum()))
    return o
res={}
for b in('zg','zr'):
    t,M=load(b); good=np.isfinite(M[:,1:]).mean(0)>.8; Q=M[:,1:][:,good]; Q=Q-np.nanmedian(Q,0); off=np.nanmedian(Q,1); W=Q-off[:,None]; use=[vals(t,W[:,i]) for i in range(W.shape[1])]
    L=np.array([u[2025][0]-u[2024][0] for u in use if 2024 in u and 2025 in u]); sp=1.4826*np.median(abs(L-np.median(L))); print('##',b,'nights',len(t),'comparison stars',good.sum(),'\n2025 minus 2024 among them: middle',round(float(np.median(L)),4),'spread',round(float(sp),4),'largest',np.sort(abs(L))[::-1][:4].round(3))
    if '--ours' in sys.argv:
        y=M[:,0]-off; o=~ecl(t); v=vals(t[o],y[o]); print({k:(round(a,3),round(e,3),n) for k,(a,e,n) in v.items()}); d=v[2025][0]-v[2024][0]; e=max(np.hypot(v[2025][1],v[2024][1]),sp); res[b]=(d,e); f={k:a for k,(a,_,_) in v.items() if 2018<=k<=2025}; s,es=line(f); print(f'2025 minus 2024: {d:+.3f} +- {e:.3f}; line 2018 to 2025: {s*7:.3f} +- {es*7:.3f}; to 2024 only:',(lambda q:f'{q[0]*6:.3f} +- {q[1]*6:.3f}')(line({k:a for k,a in f.items() if k<2025})),'comparison stars as large',float(np.mean(abs(L)>=abs(d))))
if res:
    w=np.array([1/e**2 for _,e in res.values()]); d=np.array([a for a,_ in res.values()]); m=(w*d).sum()/w.sum(); e=max(w.sum()**-.5,.01*2**.5) # the own movement is shared by both colours
    print(f'\nTOGETHER 2025 minus 2024: {m:+.3f} +- {e:.3f}, 95% range {m-1.96*e:+.3f} to {m+1.96*e:+.3f}; the old pace predicts about +0.015.','GOES ON' if m>3*e else 'TURNS' if m<-3*e else 'NEITHER GOING ON NOR STOPPING IS SHOWN')
