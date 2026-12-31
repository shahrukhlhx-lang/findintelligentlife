import sys,os; os.chdir('./data'); sys.path.insert(0,'random'); from lcs import *; from astropy.io import fits; from astropy.timeseries import LombScargle
f,a=plt.subplots(2,3,figsize=(24,11)); P=1.264302; t,fl,e=lcs(5)['3337274461842505216']; t=t+2455197.5; a[1,2].plot((t/P)%1,fl/np.median(fl),'k.'); a[1,2].set_title('Gaia folded 1.264302'); T=[];Y=[]
for i,p in enumerate(sorted(glob.glob('random/s5/*lc.fits'))):
    h=fits.open(p); d=h[1].data; k=(d['QUALITY']==0)&np.isfinite(d['SAP_FLUX']); x=d['TIME'][k]+2457000; y=d['SAP_FLUX'][k]; y=y/np.median(y)
    if len(x)>5000: n=len(x)//10; x=x[:n*10].reshape(n,10).mean(1); y=y[:n*10].reshape(n,10).mean(1)
    a[0,i].plot(x-2457000,y,'.',ms=2); a[0,i].set_title(os.path.basename(p)[:60],fontsize=8); fr=np.linspace(.1,10,100000); q=LombScargle(x,y).power(fr); j=q.argmax(); amp=np.percentile(y,95)-np.percentile(y,5); print(p[-40:],h[0].header.get('TEFF'),h[0].header.get('TESSMAG'),'P',1/fr[j],q[j],'5-95',amp); T.append(x);Y.append(y)
x,y=np.concatenate(T),np.concatenate(Y); a[1,0].plot((x/P)%1,y,'.',ms=2); a[1,0].set_title('TESS folded 1.264302'); q=np.r_[x,t]; w=np.r_[y,fl/np.median(fl)]; 
fr=np.linspace(.785,.797,60001); z=LombScargle(q,w).power(fr); print('joint P',1/fr[z.argmax()],z.max()); P2=1/fr[z.argmax()]; a[1,1].plot((x/P2/2)%1,y,'.',ms=2); a[1,1].set_title(f'TESS folded 2x{P2:.6f}'); plt.tight_layout(); plt.savefig('random/s5/tess.png',dpi=46)
