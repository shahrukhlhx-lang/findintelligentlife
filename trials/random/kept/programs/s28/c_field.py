# c_field.py : the whole circle in 9 pieces of the DECaPS DR2 colour picture (0.6 arcsec pixels), with axes
import io,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from PIL import Image
from net import get
RA,DE=265.2357,-48.1063; cd=np.cos(np.radians(DE))
for k in range(9):
    i,j=k%3-1,1-k//3; r,d=RA-i*.1334/cd,DE+j*.1334
    b=get('https://www.legacysurvey.org/viewer/cutout.jpg',f'piece{k+1}.jpg',release='DECaPS DR2, viewer layer decaps2',params=dict(ra=round(r,5),dec=round(d,5),layer='decaps2',pixscale=.6,size=800))
    if not b: continue
    im=Image.open(io.BytesIO(b)); fig,ax=plt.subplots(figsize=(13.5,13.8)); x0=-(r-RA)*0; e0=(r-RA)*cd*3600; n0=(d-DE)*3600
    ax.imshow(im,extent=[e0+240,e0-240,n0-240,n0+240]); t=np.linspace(0,7,300); ax.plot(720*np.cos(t),720*np.sin(t),'c',lw=.6); ax.set_xlim(e0+240,e0-240); ax.set_ylim(n0-240,n0+240)
    ax.set_title(f'Shot 28 piece {k+1}: DECaPS DR2 colour picture, offsets from {RA} {DE}'); ax.set_xlabel('east (arcsec)'); ax.set_ylabel('north (arcsec)'); fig.tight_layout(); fig.savefig(f'field{k+1}.png',dpi=72); plt.close()
