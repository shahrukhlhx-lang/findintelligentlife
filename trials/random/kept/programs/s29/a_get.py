# a_get.py : Legacy Survey DR10: 9 colour pieces of the circle, 9 x FITS in g r z, and the object catalogue
import io,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from PIL import Image
from net import get,total
RA,DE=313.9784,-37.3468; cd=np.cos(np.radians(DE)); V='https://www.legacysurvey.org/viewer/'
for k in range(9):
    i,j=k%3-1,1-k//3; r,d=RA-i*.1334/cd,DE+j*.1334; q=dict(ra=round(r,5),dec=round(d,5),layer='ls-dr10',pixscale=.6,size=800)
    b=get(V+'cutout.jpg',f'piece{k+1}.jpg',release='Legacy Survey DR10, viewer layer ls-dr10',params=q)
    if not b: continue
    im=Image.open(io.BytesIO(b)); print(k+1,len(b),np.asarray(im).std().round(1)); fig,ax=plt.subplots(figsize=(13.5,13.8)); e0=(r-RA)*cd*3600; n0=(d-DE)*3600
    ax.imshow(im,extent=[e0+240,e0-240,n0-240,n0+240]); t=np.linspace(0,7,300); ax.plot(720*np.cos(t),720*np.sin(t),'c',lw=.6); ax.set_xlim(e0+240,e0-240); ax.set_ylim(n0-240,n0+240)
    ax.set_title(f'Shot 29 piece {k+1}: Legacy Survey DR10 colour picture, offsets from {RA} {DE}'); ax.set_xlabel('east (arcsec)'); ax.set_ylabel('north (arcsec)'); fig.tight_layout(); fig.savefig(f'field{k+1}.png',dpi=72); plt.close()
b=get('https://datalab.noirlab.edu/tap/sync','ls.csv',release='Legacy Survey DR10 tractor, Astro Data Lab',params=dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',MAXREC=100000,QUERY="SELECT ls_id,ra,dec,type,mag_g,mag_r,mag_i,mag_z,snr_r,maskbits,shape_r,nobs_r FROM ls_dr10.tractor WHERE ra BETWEEN 313.7268 AND 314.23 AND dec BETWEEN -37.5468 AND -37.1468 AND mag_r BETWEEN 5 AND 23.5"),bad=lambda b:b[:5]!=b'ls_id',timeout=300)
print('catalogue rows',len(b.splitlines())-1 if b else 'FAILED'); print('MB',total()/1e6)
