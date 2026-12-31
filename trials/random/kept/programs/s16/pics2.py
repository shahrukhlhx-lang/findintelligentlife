# pics2.py (as pics.py, two objects per row, no double plate, a pause between questions)
# pics2.py list.csv out.png size_arcsec : one row per object (name,ra,dec,pmra,pmdec at 2017.5): oldest DSS blue/red plate and Legacy DR10 picture, with axes in arcseconds; red cross = where Gaia says the star was at the date of the picture, blue circle = place in 2017.5
import sys,csv,io,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from PIL import Image; from astropy.io import fits; from astropy.wcs import WCS; from astropy.time import Time; from net import *
L=list(csv.reader(open(sys.argv[1]))); W=float(sys.argv[3]); f,a=plt.subplots(-(-len(L)//2),6,figsize=(20,3.4*-(-len(L)//2)),squeeze=False); a=a.reshape(-1,3)
for row,A in zip(L,a):
    nm,r,d,pr,pd=row[0],*[float(q or 0) for q in row[1:5]]
    for ax,v in zip(A,('poss2ukstu_blue','poss2ukstu_red','LS')):
        ax.set_title(f'{nm} {v}: no picture',fontsize=7); ax.set_xticks([]); ax.set_yticks([])
        time.sleep(0 if (HERE/'raw/pic').exists() and any((HERE/'raw/pic').glob(nm+'_'+(v if v!='LS' else 'ls')+'*')) else 1.5)
        try:
            if v=='LS':
                b=get('https://www.legacysurvey.org/viewer/cutout.jpg',dict(ra=r,dec=d,layer='ls-dr10',pixscale=W/220,size=220),f'raw/pic/{nm}_ls.jpg','Legacy Surveys DR10','picture')
                im=np.asarray(Image.open(io.BytesIO(b)).convert('RGB')); ax.imshow(im,extent=[W/2,-W/2,-W/2,W/2]); T='about 2013-2021'; yr=2016.5; ok=im.std()>2
                if not ok: continue
            else:
                b=get('https://archive.stsci.edu/cgi-bin/dss_search',dict(v=v,r=r,d=d,e='J2000',h=W/60,w=W/60,f='fits',c='none',fov='NONE',v3=''),f'raw/pic/{nm}_{v}.fits','DSS at STScI','picture')
                h=fits.open(io.BytesIO(b))[0]; im=h.data.astype(float); w=WCS(h.header); ny,nx=im.shape; ra,de=w.all_pix2world([0,nx-1,nx/2],[ny/2,ny/2,ny/2],0); ra1,de1=w.all_pix2world([nx/2,nx/2],[0,ny-1],0)
                ex=[(ra[0]-r)*np.cos(np.radians(d))*3600,(ra[1]-r)*np.cos(np.radians(d))*3600,(de1[0]-d)*3600,(de1[1]-d)*3600]; ax.imshow(im,cmap='gray_r',origin='lower',extent=ex,vmin=np.percentile(im,5),vmax=np.percentile(im,99.3)); T=h.header.get('DATE-OBS','?')[:10]
                try: yr=Time(T.replace('T00','')).jyear
                except Exception: yr=float(T[:4]) if T[:4].isdigit() else 2017.5
            dx,dy=pr*(yr-2017.5)/1000,pd*(yr-2017.5)/1000; ax.plot(dx,dy,'r+',ms=12,mew=1); ax.plot(0,0,'o',mfc='none',mec='b',ms=12); ax.set_xlim(W/2,-W/2); ax.set_ylim(-W/2,W/2); ax.set_title(f'{nm[-12:]} {v} {T}',fontsize=7); ax.set_xticks([-20,0,20]); ax.set_yticks([-20,0,20]); ax.tick_params(labelsize=6); ax.set_xlabel('arcsec (east left)',fontsize=6)
        except Exception as e: print(nm,v,repr(e)[:100])
plt.tight_layout(); plt.savefig(sys.argv[2],dpi=65); print(sys.argv[2],'MB so far',round(total(),1))
