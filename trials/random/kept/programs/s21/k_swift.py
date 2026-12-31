# k_swift.py : the glow in Swift XRT pointing 00096652001 (6 December 2022, 2258 s). Same circle, same rings, 0.5-2.3 keV
from fetch import get,H; import numpy as np
from astropy.io import fits
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
U='https://heasarc.gsfc.nasa.gov/FTP/swift/data/obs/2022_12/00096652001/xrt/event/sw00096652001xpcw3po_cl.evt.gz'
import re; q=open(H/'queries.csv').read(); m=re.search(r'https://\S*?00096652001/xrt/event/',q)[0]; b=get(m+'sw00096652001xpcw3po_cl.evt.gz','raw/sw00096652001xpcw3po_cl.evt.gz','Swift archive, processed level 2')
h=fits.open(H/'raw/sw00096652001xpcw3po_cl.evt.gz'); e=h[1].data; hd=h[1].header; print({k:hd.get(k) for k in ('DATE-OBS','DATE-END','EXPOSURE','OBJECT','RA_PNT','DEC_PNT')}, len(e))
i=[n for n in range(1,40) if hd.get(f'TTYPE{n}')=='X'][0]; j=[n for n in range(1,40) if hd.get(f'TTYPE{n}')=='Y'][0]
X=(e['X']-hd[f'TCRPX{i}'])*hd[f'TCDLT{i}']*3600; Y=(e['Y']-hd[f'TCRPX{j}'])*hd[f'TCDLT{j}']*3600; r0,d0=hd[f'TCRVL{i}'],hd[f'TCRVL{j}']
from astropy.wcs import WCS
w=WCS(naxis=2); w.wcs.crpix=[hd[f'TCRPX{i}'],hd[f'TCRPX{j}']]; w.wcs.cdelt=[hd[f'TCDLT{i}'],hd[f'TCDLT{j}']]; w.wcs.crval=[r0,d0]; w.wcs.ctype=['RA---TAN','DEC--TAN']
gx,gy=w.all_world2pix(131.2662,-70.4793,1); px=2.36; E=e['PI']/100; k=(E>.5)&(E<2.3); x,y=(e['X'][k]-gx)*px,(e['Y'][k]-gy)*px
cx,cy=(500.5-gx)*px,(500.5-gy)*px; print('glow is',round(np.hypot(cx,cy)/60,1),'arcmin from the middle of the camera picture'); d=np.hypot(x,y); fov=lambda a,c:np.hypot(a-cx,c-cy)<690
g=np.arange(-1500,1501,6.); GX,GY=np.meshgrid(g,g); G=np.hypot(GX,GY); F=fov(GX,GY); D0=np.hypot(GX-cx,GY-cy); dx=np.hypot(x-cx,y-cy)
n=(d<200).sum(); a=((G<200)&F).sum()/100; o=fov(x,y)&(d>240); print(f'inside 200": {n} photons, {a:.1f} sq arcmin on the camera')
lo,hi=D0[(G<200)&F].min(),D0[(G<200)&F].max(); m=o&(dx>=lo)&(dx<=hi); A=(F&(G>240)&(D0>=lo)&(D0<=hi)).sum()/100; print(f'background at the same distance from the middle ({lo:.0f}-{hi:.0f}"): {m.sum()} photons in {A:.1f} sq arcmin -> expected {m.sum()*a/A:.1f}; excess {n-m.sum()*a/A:.1f} +- {np.sqrt(n+m.sum()*(a/A)**2):.1f}')
from scipy.ndimage import gaussian_filter
fig,ax=plt.subplots(figsize=(9,8)); B=np.arange(-1500,1501,8); ax.imshow(gaussian_filter(np.histogram2d(y,x,[B,B])[0],3),origin='lower',extent=[-1500,1500]*2,cmap='inferno',vmax=.08); ax.add_patch(plt.Circle((0,0),200,fill=False,color='c')); ax.set_xlim(-1300,700); ax.set_ylim(-700,1300); ax.set_title('shot 21, Swift XRT 0.5-2.3 keV, 2269 s; ring = the glow'); ax.set_xlabel('arcsec, west to the right'); ax.set_ylabel('arcsec north'); plt.savefig(H/'pic_swift.png',dpi=70)
