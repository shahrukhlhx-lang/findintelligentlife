# i_second.py : ZTF single measurements (r and g) of the odd stars and of the second vanishing star; deep dips, jumps, the days when Gaia saw something; and the distance and direction to all neighbours within 8 arcsec
import csv,io,pathlib,numpy as np; from fetch import get
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
H=pathlib.Path(__file__).parent; G=[(int(r['source_id']),float(r['ra']),float(r['dec']),float(r['phot_g_mean_mag'] or 99)) for r in csv.DictReader(open(H/'raw/gaia3.csv'))]; L=dict(np.load(H/'lc.npz')); O=[(285.85766,-12.30062),(285.92158,-12.32700),(286.09977,-12.35416),(286.08113,-12.27083),(285.84102,-12.32153)]
fig,ax=plt.subplots(5,1,figsize=(16,20)); J=2455197.5
for a,(ra,de) in zip(ax,O):
    q=[(np.hypot((r-ra)*np.cos(np.radians(de)),d-de)*3600,round((r-ra)*np.cos(np.radians(de))*3600,1),round((d-de)*3600,1),round(g,1),i) for i,r,d,g in G if abs(d-de)<.0045 and abs(r-ra)<.0045]; q.sort(); print(ra,de,q[0][4],'neighbours within 14" brighter than own+2:',[(round(x[0],1),x[1],x[2],x[3]) for x in q[1:] if x[0]<14 and x[3]<q[0][3]+2])
    k=L['sid']==q[0][4]; t,y,e=[L[c][k].astype(float) for c in 'tfe']; m=np.nanmedian(y); g=e/m<.2; a.errorbar(t[g],y[g]/m,e[g]/m,fmt='ko',ms=4,label='Gaia G')
    for b,col in (('r','r'),('g','g')):
        x=get('https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves',f'raw/ztf_{ra}_{de}_{b}.csv','ZTF newest release at IRSA today',dict(POS=f'CIRCLE {ra} {de} 0.0003',BANDNAME=b,FORMAT='CSV',BAD_CATFLAGS_MASK=32768),timeout=200); r=list(csv.DictReader(io.StringIO((x or b'').decode())))
        if not r: print('  ZTF',b,'NOT CHECKED or empty'); continue
        T=np.array([float(o['hjd']) for o in r])-J; mg=np.array([float(o['mag']) for o in r]); o=np.array([o['oid'] for o in r]); f=np.zeros(len(T))
        for v in set(o): w=o==v; f[w]=10**(-.4*(mg[w]-np.median(mg[w])))
        a.plot(T,f,'.',color=col,ms=3,alpha=.4,label=f'ZTF {b}'); z=[(c-d/2,c+d/2) for c,d in ((3059.2,4),(3157,4),(3244.3,4),(3249.3,4))]; print(f'  ZTF {b}: {len(f)} points, days {T.min():.0f}-{T.max():.0f}, below half light {(f<.5).sum()}, above 1.4 {(f>1.4).sum()}, scatter {100*f.std():.1f}%; when Gaia jumped:',[(round(u+2),int(((T>u)&(T<v)).sum()),round(float(np.median(f[(T>u)&(T<v)])),2)) for u,v in z if ((T>u)&(T<v)).any()])
    a.set_title(f'shot 23: {ra} {de}'); a.set_xlabel('days since 1 January 2010'); a.set_ylabel('light / median'); a.set_ylim(0,1.8); a.legend(loc='lower right')
plt.tight_layout(); plt.savefig(H/'pic_second.png',dpi=50)
