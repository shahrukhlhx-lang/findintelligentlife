# d_checks.py : shot 14: other scans and modern pictures at the three places; known asteroids and comets on the red plate's night (SkyBoT)
import sys; sys.path.insert(0,'../s11'); from hips import *; import numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
O=[('bar',132.45239,-63.97070),('disc',132.61985,-64.02398),('arc',132.38937,-64.22842)]; H=[('CDS/P/DSS2/red','DSS2 red (CDS)'),('CDS/P/DSS2/blue','DSS2 blue (CDS)'),('CDS/P/2MASS/color','2MASS'),('CDS/P/SkyMapper/DR4/color','SkyMapper DR4'),('CDS/P/SkyMapper-color-IRG','SkyMapper DR1'),('CDS/P/DECaPS/DR2/color','DECaPS DR2')]
fig,ax=plt.subplots(3,len(H),figsize=(3.6*len(H),11))
for i,(n,r,d) in enumerate(O):
    for j,(h,t) in enumerate(H):
        a=ax[i,j]; a.set_title(f'{n}: {t}',fontsize=8); im=field(14,r,d,h,f'{n}_{j}',240,1/60) if not (i and not (W/f's14/{O[0][0]}_{j}.jpg').exists()) else None
        if im: a.imshow(np.asarray(im),extent=(30,-30,-30,30)); print(n,t,'mean',np.asarray(im).mean().round(1))
plt.suptitle('Shot 14: the three places in other pictures (arcsec, north up, east left)'); plt.tight_layout(); plt.savefig('others.png',dpi=55)
f=get(14,'https://vo.imcce.fr/webservices/skybot/skybotconesearch_query.php','skybot.txt',{'-ep':'1991-01-20T15:10:00','-ra':132.45239,'-dec':-63.9707,'-rd':0.5,'-mime':'text','-output':'object','-loc':'413','-filter':0,'-from':'fil'},release='SkyBoT, live',timeout=120); print(f and f.read_text()[:1500])
for v in (2,4,5): # UKST blue, red, infrared of SuperCOSMOS (Edinburgh), another scanner
    f=get(14,'http://www-wfau.roe.ac.uk/sss/cgi-bin/pixel.cgi',f'sss_{v}.html',dict(ra='132.507',dec='-64.0686',equinox='J2000',mime='fits',size='5',waveband=v),release='SuperCOSMOS',timeout=100,tries=2); print(v,f and f.read_bytes()[:300])
