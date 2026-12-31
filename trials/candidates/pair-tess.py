# TESS: light of the middle pixels minus sky and minus what runs along with the outer pixels; eclipse times, depths, wave. Dilution by neighbours is unknown, so sizes are given as share of the eclipse depth too.
import runpy,pathlib,io,zipfile,numpy as np; from astropy.io import fits; from scipy.optimize import curve_fit
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
D=pathlib.Path(__file__).parent; N=runpy.run_path(str(D/'pair-net.py')); H,P,T0,PH1,PH2=[N[k] for k in('H','P','T0','PH1','PH2')]; c1,c2=PH1-.016,PH2+.0045
fg,ax=plt.subplots(5,1,figsize=(13,17))
for a,s in zip(ax,(8,35,62,89,99)):
    z=zipfile.ZipFile(io.BytesIO((H/f'raw/tess_{s:03d}.zip').read_bytes())); h=fits.open(io.BytesIO(z.read(z.namelist()[0]))); T=h[1].data; g=(T['QUALITY']==0)&np.isfinite(T['TIME']); t=T['TIME'][g]+57000-.5+.5; F=T['FLUX'][g].astype(float)
    t=T['TIME'][g]+2457000-2400000.5; M=np.nanmedian(F,0); hd=h[1].header; x,y=h[2].header.get('CRPIX1'),h[2].header.get('CRPIX2'); A=np.zeros((7,7),bool); A[3,3]=1; A[3,2]=A[3,4]=A[2,3]=A[4,3]=1
    bg=np.ones((7,7),bool); bg[1:6,1:6]=0; sky=np.nanmedian(F[:,bg],1); q=np.nansum(F[:,A]-sky[:,None],1)
    n=max(1,round((1/24)/np.median(np.diff(t)))); k=len(t)//n*n; tb=t[:k].reshape(-1,n).mean(1); qb=np.median(q[:k].reshape(-1,n),1); sb=np.median(sky[:k].reshape(-1,n),1); w=(t[:k].reshape(-1,n).ptp(1) if hasattr(t,'ptp') else np.ptp(t[:k].reshape(-1,n),1))<.2; tb,qb,sb=tb[w],qb[w],sb[w]
    ph=((tb-T0)/P)%1; d=lambda c:(ph-c+.5)%1-.5; clean=sb<np.percentile(sb,85); e1,e2=abs(d(c1))<.04,abs(d(c2))<.04; o=~e1&~e2&clean
    # model: constant, line and sky for each half of the sector + one wave at P + two gauss eclipses
    half=(tb>tb[np.argmax(np.diff(tb))]).astype(float); X=[1-half,half,(tb-tb.mean())/10*(1-half),(tb-tb.mean())/10*half,(sb-np.median(sb))/sb.std(),np.cos(2*np.pi*ph),np.sin(2*np.pi*ph)]
    def mod(par,full=False):
        s1,s2,w_=par; Y=np.array(X+[-np.exp(-.5*((d(c1)-s1)/w_)**2),-np.exp(-.5*((d(c2)-s2)/w_)**2)]).T; W=np.ones(len(tb))/1.; c=np.linalg.lstsq(Y[clean],qb[clean],rcond=None)[0]; r=qb-Y@c; return (c,r,Y) if full else r[clean]
    from scipy.optimize import least_squares
    sc=1.4826*np.median(abs(np.diff(qb[o])))/2**.5; R=least_squares(lambda p:mod(p)/sc,[0,0,.013],loss='soft_l1',bounds=([-.03,-.03,.006],[.03,.03,.03])); c,r,Y=mod(R.x,True); f=c[0]*np.mean(1-half)+c[1]*np.mean(half)
    rms=1.4826*np.median(abs(r[clean])); C=np.linalg.inv(R.jac.T@R.jac); es=np.sqrt(np.diag(C))*max(1,rms/sc); eC=np.sqrt(np.diag(np.linalg.pinv(Y[clean].T@Y[clean])))*rms*2 # x2: neighbouring points are not independent
    print(f's{s} {tb[0]:.1f} to {tb[-1]:.1f} pictures {len(t)} hours used {clean.sum()} | light {f:.0f} | hours in eclipse 1,2: {(e1&clean).sum()} {(e2&clean).sum()} | depth 1 {c[7]:.1f}+-{eC[7]:.1f}, depth 2 {c[8]:.1f}+-{eC[8]:.1f} | shift (days) {R.x[0]*P:.3f}+-{es[0]*P:.3f}, {R.x[1]*P:.3f}+-{es[1]*P:.3f} | width {R.x[2]:.4f} | wave {np.hypot(c[5],c[6]):.1f}+-{eC[5]:.1f}, faintest at {(np.arctan2(c[6],c[5])/2/np.pi+.5)%1:.2f}, share of mean depth {np.hypot(c[5],c[6])/np.mean(c[7:9]):.3f} | scatter {rms:.1f}, hour to hour {sc:.1f}')
    a.plot(tb[~clean],qb[~clean],'.',c='.8'); a.plot(tb[clean],qb[clean],'k.',ms=3); a.plot(tb,Y@c,'r-',lw=.7); a.set_title(f'TESS sector {s}: middle five pixels minus sky, electrons per second, hourly; red: model'); a.set_ylim(*np.percentile(qb[clean],[.2,99.8])+[-3,3])
    for u in np.arange(np.floor((tb[0]-T0)/P),(tb[-1]-T0)/P+1):
        a.axvline(T0+(u+c1)*P,c='b',lw=.4); a.axvline(T0+(u+c2)*P,c='g',lw=.4)
    a.set_xlim(tb[0]-.3,tb[-1]+.3)
plt.tight_layout(); plt.savefig(H/'tess.png',dpi=65)
