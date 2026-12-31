# g_links.py : shot 15: opens once the public Legacy Survey picture and the IRSA light-curve question of each odd thing
import sys; sys.path.insert(0,'../s11'); from lib import *
for k,r,d in (('1',41.16670,1.75789),('2',41.28674,1.76654),('3',41.26321,1.74944)):
    f=get(15,'https://www.legacysurvey.org/viewer/jpeg-cutout',f'link_{k}.jpg',dict(ra=r,dec=d,layer='ls-dr10',pixscale='0.262',size=256),release='Legacy Survey DR10 viewer',timeout=90,tries=2); print(k,f'https://www.legacysurvey.org/viewer/jpeg-cutout?ra={r}&dec={d}&layer=ls-dr10&pixscale=0.262&size=256',f and f.stat().st_size)
from PIL import Image; import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
fig,ax=plt.subplots(1,3,figsize=(16,5.8))
for k,a in zip('123',ax):
    p=W/f's15/link_{k}.jpg'
    if p.exists(): a.imshow(Image.open(p),extent=(33.5,-33.5,-33.5,33.5)); a.set(title=f'Shot 15, odd thing {k}: Legacy Survey DR10 g,r,i,z',xlabel='arcsec east',ylabel='arcsec north')
plt.tight_layout(); plt.savefig('odd_pictures.png',dpi=65)
