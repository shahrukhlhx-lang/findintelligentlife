# e2_ring3.py : picture of the third ring of b2_rings.py
import csv,io,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from PIL import Image
from net import get
r=list(csv.DictReader(open('rings.csv')))[0]; b=get('https://www.legacysurvey.org/viewer/cutout.jpg','zoom_ring3.jpg',release='Legacy Survey DR10, viewer layer ls-dr10',params=dict(ra=r['ra'],dec=r['dec'],layer='ls-dr10',pixscale=.267,size=300))
fig,a=plt.subplots(figsize=(6,6.3)); a.imshow(Image.open(io.BytesIO(b)),extent=[40,-40,-40,40]); t=np.linspace(0,7,100); q=float(r['radius_arcsec']); a.plot(q*np.cos(t),q*np.sin(t),'w',lw=.5); a.set_title(f"Shot 29 ring 3 at {r['ra']} {r['dec']}, offsets in arcsec"); fig.savefig('ring3.png',dpi=70)
open('eye.csv','a').write(f"ring 3,{r['ra']},{r['dec']},chance circle,stars and small galaxies of different brightness\n")
