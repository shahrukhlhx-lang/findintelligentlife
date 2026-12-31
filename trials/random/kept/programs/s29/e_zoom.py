# e_zoom.py : pictures of the 2 rings, 8 by-eye places, 30 random places (seed 29), empty rectangles in g and r
import csv,io,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from PIL import Image
from net import get
RA,DE=313.9784,-37.3468; cd=np.cos(np.radians(DE)); V='https://www.legacysurvey.org/viewer/cutout.jpg'
L=[('ring '+r['id'],float(r['x_arcsec']),float(r['y_arcsec']),80,float(r['step_or_radius'])) for r in csv.DictReader(open('rows.csv'))]+[('galaxy with outer arc',-87,79,60,0),('spiral',-44,274,60,0),('galaxy group',70,-370,80,0),('dark square',500,195,120,0),('dark spot',407,5,50,0),('row of 3 blobs',-487,456,60,0),('galaxy',66,-502,60,0),('square of noise',-60,-395,120,0),('coloured shell stars',58,-415,50,0),('short line',118,281,50,0)]
w=csv.writer(open('zoom_places.csv','w')); w.writerow('what ra dec x_arcsec y_arcsec width_arcsec'.split())
def pic(a,n,x,y,s,r,f):
    ra,de=round(RA+x/cd/3600,5),round(DE+y/3600,5); b=get(V,f,release='Legacy Survey DR10, viewer layer ls-dr10',params=dict(ra=ra,dec=de,layer='ls-dr10',pixscale=round(s/300,3),size=300)); w.writerow([n,ra,de,x,y,s])
    if b: a.imshow(Image.open(io.BytesIO(b)),extent=[s/2,-s/2,-s/2,s/2])
    if r: t=np.linspace(0,7,100); a.plot(r*np.cos(t),r*np.sin(t),'w',lw=.4)
    a.set_title(f'{n} {ra} {de}',fontsize=7); a.tick_params(labelsize=6)
fig,A=plt.subplots(3,4,figsize=(15,12))
for a,(n,x,y,s,r) in zip(A.ravel(),L): pic(a,n,x,y,s,r,f"zoom_{n.replace(' ','_')}.jpg")
fig.suptitle('Shot 29: rings of the search and places picked by eye, offsets in arcsec, east left'); fig.tight_layout(); fig.savefig('zoom.png',dpi=68); plt.close()
g=np.random.default_rng(29); fig,A=plt.subplots(5,6,figsize=(15,13)); n=0
while n<30:
    x,y=g.uniform(-720,720,2)
    if np.hypot(x,y)<720: pic(A.ravel()[n],f'rnd {n+1}',round(x,1),round(y,1),60,0,f'rnd{n+1}.jpg'); n+=1
fig.suptitle('Shot 29: 30 random places (seed 29), 60 arcsec wide, offsets in arcsec'); fig.tight_layout(); fig.savefig('randoms.png',dpi=65)
