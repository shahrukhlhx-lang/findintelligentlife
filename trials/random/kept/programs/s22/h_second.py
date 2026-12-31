# h_second.py ra dec period tag : ZTF single measurements (IRSA, r and g), folded on the Gaia period and searched on their own; Legacy Survey picture; Legacy Survey catalogue row (NOIRLab copy is slow, so the viewer's own list is asked)
import sys,io,csv,json,numpy as np; from fetch import get,H; from astropy.timeseries import LombScargle; from PIL import Image
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
ra,de,P=map(float,sys.argv[1:4]); tag=sys.argv[4]; fig,ax=plt.subplots(1,4,figsize=(24,6))
for a,b in zip(ax,('r','g')):
    x=get('https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves',f'raw/ztf_{tag}_{b}.csv','ZTF newest release at IRSA today',dict(POS=f'CIRCLE {ra} {de} 0.0004',BANDNAME=b,FORMAT='CSV',BAD_CATFLAGS_MASK=32768),timeout=200)
    r=list(csv.DictReader(io.StringIO((x or b'').decode()))); print('ZTF',b,len(r),'points',{o['oid'] for o in r})
    if len(r)<20: continue
    t=np.array([float(o['hjd']) for o in r]); m=np.array([float(o['mag']) for o in r]); e=np.array([float(o['magerr']) for o in r]); o=np.array([o['oid'] for o in r]); f=np.zeros(len(t))
    for q in set(o): k=o==q; f[k]=10**(-.4*(m[k]-np.median(m[k])))
    e=e*.921*f; g=abs(f-1)<6*1.48*np.median(abs(f-1)); t,f,e=t[g],f[g],e[g]; fr=np.arange(1/400,1/1.2,1/np.ptp(t)/5); L=LombScargle(t,f,e); p=L.power(fr); j=p.argmax(); w=abs(fr-1/P)<1.5/np.ptp(t); jj=np.flatnonzero(w)[p[w].argmax()] if w.any() else j
    c=L.model_parameters(1/P); print(f'  own best period {1/fr[j]:.4f} d power {p[j]:.3f} chance {L.false_alarm_probability(p[j]):.1e}; at the Gaia period: power {L.power(1/P):.3f}, single-trial chance {L.false_alarm_probability(L.power(1/P),method="single"):.1e}, half swing {100*np.hypot(c[1],c[2]):.1f}%; best near it {1/fr[jj]:.3f} d; scatter {100*f.std():.1f}% median error {100*np.median(e):.1f}%')
    bb=np.arange(t.min(),t.max()+90,90); q=np.digitize(t,bb); u=[(t[q==i].mean(),np.median(f[q==i]),1.25*f[q==i].std()/np.sqrt((q==i).sum())) for i in set(q) if (q==i).sum()>3]; u.sort(); ax[3].errorbar([v[0]-2457388.5 for v in u],[v[1] for v in u],[v[2] for v in u],fmt='o-',color=dict(r='r',g='g')[b],label=b); np.savetxt(H/f'ztf90_{tag}_{b}.txt',u,header='hjd flux error'); ax[3].set_title(f'{tag} ZTF, 90-day medians'); ax[3].set_xlabel('days since 1 January 2016'); ax[3].legend()
    ph=t/P%1; a.plot(np.r_[ph,ph+1],np.r_[f,f],'.',color='.7'); B=np.linspace(0,1,13); q=np.digitize(ph,B)-1; y=[(np.average(f[q==i],weights=1/e[q==i]**2),1/np.sqrt((1/e[q==i]**2).sum())) if (q==i).any() else (np.nan,0) for i in range(12)]; xx=(B[1:]+B[:-1])/2; a.errorbar(np.r_[xx,xx+1],[u[0] for u in y]*2,[u[1] for u in y]*2,fmt='ro'); a.set_title(f'{tag} ZTF {b}, folded on {P} d'); a.set_xlabel('phase'); a.set_ylabel('flux / median'); a.set_ylim(.4,1.6)
b=get('https://www.legacysurvey.org/viewer/jpeg-cutout',f'raw/ls_{tag}.jpg','Legacy Survey DR10',dict(ra=ra,dec=de,layer='ls-dr10',pixscale=.262,size=160)); 
if b: ax[2].imshow(Image.open(io.BytesIO(b)),extent=[21,-21,-21,21]); ax[2].set_title(f'{tag} Legacy Survey DR10 grz'); ax[2].set_xlabel('arcsec, east left')
b=get('https://www.legacysurvey.org/viewer/ls-dr10/1/cat.json',f'raw/lscat_{tag}.json','Legacy Survey DR10 viewer list',dict(ralo=ra-.002,rahi=ra+.002,declo=de-.002,dechi=de+.002))
if b: print(b[:900])
plt.tight_layout(); plt.savefig(H/f'pic_second_{tag}.png',dpi=50)
