# l_optical.py : visible light at the glow: Legacy Survey viewer (DR10 where it exists), unWISE infrared, DSS red plate from STScI. Draws the X-ray glow ring and the photons (0.6-2.3 keV) on top.
from fetch import get,H; import io,numpy as np
from PIL import Image
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
R,D=131.2662,-70.4793; N=700; px=1.0
im=[]
for lay in ('ls-dr10','unwise-neo7'):
    b=get('https://www.legacysurvey.org/viewer/jpeg-cutout',f'raw/{lay}.jpg',lay,dict(ra=R,dec=D,layer=lay,pixscale=px,size=N)); 
    if b: im.append((lay,np.array(Image.open(io.BytesIO(b)))))
b=get('https://archive.stsci.edu/cgi-bin/dss_search','raw/dss_red.gif','DSS2 red',dict(v='poss2ukstu_red',r=R,d=D,e='J2000',h=N*px/60,w=N*px/60,f='gif',c='none'))
if b and b[:3]==b'GIF': im.append(('DSS2 red',np.array(Image.open(io.BytesIO(b)).convert('L'))))
e=np.load(H/'field.npz'); x=-(e['RA']-R)*np.cos(np.radians(D))*3600; y=(e['DEC']-D)*3600; E=e['PI']/1000; k=(E>.6)&(E<2.3)&(abs(x)<340)&(abs(y)<340)
fig,ax=plt.subplots(1,len(im),figsize=(12*len(im),12),squeeze=False)
for a,(n,q) in zip(ax[0],im):
    h=N*px/2; a.imshow(q,extent=[-h,h,-h,h],cmap='gray'); a.plot(x[k],y[k],'c.',ms=3); a.add_patch(plt.Circle((0,0),200,fill=False,color='lime')); a.set_title(f'shot 21, {n}; points = eROSITA photons, ring = glow'); a.set_xlabel('arcsec, west to the right'); a.set_ylabel('arcsec north'); print(n,q.shape,q.mean())
plt.tight_layout(); plt.savefig(H/'pic_optical.png',dpi=55)
