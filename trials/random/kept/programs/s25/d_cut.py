# d_cut.py : fine Legacy Survey pictures of the picks (24) and of the 30 random points; cross = the place, small circles = Gaia objects
import csv,io,pathlib,numpy as np; from fetch import get,H; from PIL import Image
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
A=[(float(r['ra']),float(r['dec']),float(r['phot_g_mean_mag'] or 99)) for r in csv.DictReader(open(H/'raw/gaia3.csv'))]
def grid(L,name,ttl,c):
    r=-(-len(L)//c); fig,ax=plt.subplots(r,c,figsize=(4*c,4.3*r))
    for a,(ra,de,t) in zip(ax.ravel(),L):
        b=get('https://www.legacysurvey.org/viewer/jpeg-cutout',f'raw/cut/{ra}_{de}.jpg','Legacy Survey DR10',dict(ra=ra,dec=de,layer='ls-dr10',pixscale=.3,size=120))
        if b: a.imshow(Image.open(io.BytesIO(b)),extent=[18,-18,-18,18])
        for x,y,g in A:
            u,v=(x-float(ra))*np.cos(np.radians(float(de)))*3600,(y-float(de))*3600
            if abs(u)<18 and abs(v)<18: a.plot(u,v,'o',mfc='none',mec='w',ms=9,mew=.6); a.text(u,v+1.5,f'{g:.1f}',color='w',fontsize=8)
        a.set_title(f'{t} {ra} {de}',fontsize=9); a.set_xlabel('arcsec, east left',fontsize=8)
    fig.suptitle(ttl); plt.tight_layout(); plt.savefig(H/name,dpi=50); plt.close()
grid([(r['ra'],r['dec'],r['kind']) for r in csv.DictReader(open(H/'pick.csv'))],'pic_picks.png','shot 25, Legacy Survey, picks; circles = Gaia with its G',6)
grid([(r['ra'],r['dec'],'random') for r in csv.DictReader(open(H/'random30.csv'))],'pic_random30.png','shot 25, Legacy Survey, 30 random points; circles = Gaia with its G',6)
