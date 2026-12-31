# zp.py out.png ztf.csv [period] ... : plot ZTF curve, periodogram, folded
import sys,csv,numpy as np; from astropy.timeseries import LombScargle; import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
fs=sys.argv[2:]; fig,a=plt.subplots(len(fs),3,figsize=(18,4*len(fs)),squeeze=False)
for f,ax in zip(fs,a):
    r=list(csv.DictReader(open(f))); g={}
    for x in r:
        if int(x['catflags'])==0: g.setdefault((x['filtercode'],x['oid']),[]).append((float(x['mjd']),float(x['mag']),float(x['magerr'])))
    P=[]
    for k,v in sorted(g.items()):
        v=np.array(v)
        if len(v)<40: continue
        ax[0].errorbar(v[:,0],v[:,1]-np.median(v[:,1]),v[:,2],fmt='.',ms=3,lw=.4,label=k[0]); y=v[:,1]-np.median(v[:,1]); ok=abs(y)<5*1.48*np.median(abs(y))+.05
        fr=np.linspace(1/1000,3,300000); p=LombScargle(v[ok,0],y[ok],v[ok,2]).power(fr); fr2=fr; ax[1].semilogx(1/fr,p,lw=.5); j=p.argmax(); print(f,k,len(v),'best period %.4f power %.2f'%(1/fr[j],p[j]),'amp p5-95 %.3f'%np.subtract(*np.percentile(y,[95,5]))); P.append((p[j],1/fr[j],v[ok,0],y[ok]))
    if P:
        b=max(P,key=lambda q:q[0])[1]
        for q in P: ax[2].plot(q[2]/b%1,q[3],'.',ms=3)
        ax[2].set_title('folded %.4f'%b); ax[0].invert_yaxis(); ax[2].invert_yaxis(); ax[0].legend(); ax[0].set_title(f)
plt.tight_layout(); plt.savefig(sys.argv[1],dpi=55)
