# TESS pictures (TESScut, 5 x 5 pixels, one sector each) of the star of look 2 and of look 9: light curve of the middle pixels minus sky, rhythms 0.05 to 13 days
import runpy,pathlib,io,zipfile,numpy as np; from astropy.io import fits; from astropy.timeseries import LombScargle
N=runpy.run_path(str(pathlib.Path(__file__).with_name('follow-up-net.py'))); get=N['get']; H=N['H']; out={}
for w,r,d,s in (('look2',43.6029,36.8483,58),('look9',59.58384,36.83328,59)):
    b=get('https://mast.stsci.edu/tesscut/api/v0.1/astrocut',f'tess_{w}_s{s}.zip',dict(ra=r,dec=d,x=5,y=5,sector=s),timeout=300)
    if not b: print(w,'not loaded'); continue
    z=zipfile.ZipFile(io.BytesIO(b)); h=fits.open(io.BytesIO(z.read(z.namelist()[0]))); T=h[1].data; g=(T['QUALITY']==0)&np.isfinite(T['TIME']); t=T['TIME'][g]; F=T['FLUX'][g].astype(float); print('\n',w,len(b)/1e6,'MB',g.sum(),'pictures, days',t[0],t[-1],'middle picture\n',np.nanmedian(F,0).round(0))
    c=F[:,2,2]+(F[:,1,2]+F[:,3,2]+F[:,2,1]+F[:,2,3] if w=='look2' else 0); sky=np.nanmedian(F.reshape(len(F),-1),1); 
    y=c/np.nanmedian(c); k=np.isfinite(y)&(abs(y-1)<10*np.nanmedian(abs(y-1))); t,y=t[k],y[k]
    n=6 if w=='look2' else 18; m=len(t)//n*n; t=t[:m].reshape(-1,n).mean(1); y=np.median(y[:m].reshape(-1,n),1)
    for part,k in (('all',t>0),('first orbit',t<np.mean([t[0],t[-1]])),('second orbit',t>=np.mean([t[0],t[-1]]))):
        a=t[k]; q=y[k]-np.polyval(np.polyfit(a-a.mean(),y[k],2),a-a.mean()); f=np.linspace(1/13,20,40000); p=LombScargle(a,q).power(f); o=np.argsort(-p); s_=[]
        for i in o:
            if all(abs(f[i]-x)>.06 for x in s_): s_.append(f[i])
            if len(s_)==5: break
        P=1/s_[0]; A=np.c_[np.ones(len(a)),np.sin(2*np.pi*a/P),np.cos(2*np.pi*a/P)]; cc=np.linalg.lstsq(A,q,rcond=None)[0]; print('  ',part,len(a),'scatter',round(q.std(),5),'point to point',round(np.std(np.diff(q))/2**.5,5),'strongest',[(round(1/x,3),round(float(p[np.argmin(abs(f-x))]),3)) for x in s_],'half swing',round(float(np.hypot(*cc[1:])),5))
    out[w+'_t']=t; out[w+'_y']=y; out[w+'_F']=np.nanmedian(F,0)
np.savez(H/'tess.npz',**out)
