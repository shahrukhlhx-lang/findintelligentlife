# h_ps.py : Pan-STARRS colour pictures (MAST) of the same seven places, because the Legacy Survey has none here; ring = the 15 arcsec that SPHEREx light was summed in
import io; from fetch import get,H; from PIL import Image
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
P=[(141.82442,-27.96995),(141.86772,-28.00104),(142.1649,-28.01153),(142.01743,-27.8565),(141.892,-28.1006),(141.96169,-27.88925),(141.8311,-27.9569)]; fig,ax=plt.subplots(2,4,figsize=(24,12.5))
for a,(r,d) in zip(ax.ravel(),P):
    n=f'{r}_{d}'; b=get('https://ps1images.stsci.edu/cgi-bin/ps1filenames.py',f'raw/ps_{n}.txt','Pan-STARRS DR2 stack',dict(ra=r,dec=d,filters='giy')); f={x.split()[4]:x.split()[7] for x in (b or b'').decode().split('\n')[1:] if x}
    if len(f)<3: a.set_title(n+' none'); print(n,f); continue
    j=get('https://ps1images.stsci.edu/cgi-bin/fitscut.cgi',f'raw/ps_{n}.jpg','Pan-STARRS DR2 stack',dict(ra=r,dec=d,size=240,output_size=480,format='jpg',red=f['y'],green=f['i'],blue=f['g'],autoscale=99))
    if j: a.imshow(Image.open(io.BytesIO(j)),extent=[30,-30,-30,30]); a.add_patch(plt.Circle((0,0),15,fill=False,color='w'))
    a.set_title(f'shot 24 Pan-STARRS y,i,g {r} {d}'); a.set_xlabel('arcsec, east left')
plt.tight_layout(); plt.savefig(H/'pic_ps.png',dpi=45)
