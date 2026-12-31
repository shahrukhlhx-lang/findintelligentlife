import numpy as np; from astropy.io import fits; from astropy.wcs import WCS; from scipy.ndimage import map_coordinates; from scipy.optimize import curve_fit; import warnings; warnings.filterwarnings('ignore'); from PIL import Image
h=fits.open('s3/stsci_poss2ukstu_blue.gif')[0]; d=h.data.astype(float); w=WCS(h.header)
x,y=w.all_world2pix([[212.0865,-46.4848]],0)[0]; sc=60*60/2119; print('scale',sc,x,y)
# ends: offsets arcsec from centre (east+, north+): zoom px*0.45
e=[((200-148)*.45,(200-305)*.45),((200-232)*.45,(200-152)*.45)]; c=np.cos(np.radians(46.4848))
P=[w.all_world2pix([[212.0865+a/3600/c,-46.4848+b/3600]],0)[0] for a,b in e]; P=np.array(P); u=P[1]-P[0]; L=np.hypot(*u); u/=L; n=np.array([-u[1],u[0]])
g=lambda s,a,m,k,b:a*np.exp(-.5*((s-m)/k)**2)+b; s=np.arange(-7,7.01,.25); print('len arcsec',L*sc)
for f in np.linspace(-.06,1.06,15):
    prof=np.mean([map_coordinates(d,[(P[0]+u*(L*f+j))[1]+n[1]*s,(P[0]+u*(L*f+j))[0]+n[0]*s],order=1) for j in np.linspace(-1.2,1.2,5)],0)
    try: p,_=curve_fit(g,s,prof,[prof.max()-np.median(prof),s[prof.argmax()],1,np.median(prof)]); print(f"{f:.2f} peak {p[0]:.0f} offset {p[1]*sc:+.2f}\" FWHM {abs(p[2])*2.355*sc:.2f}\" bg {p[3]:.0f}")
    except Exception as E: print(f,'nofit')
# faint star widths
m=np.median(d); r=[]
for yy in range(30,2080,1):
  if len(r)>200: break
  for xx in range(30,2080,7):
    b=d[yy-1:yy+2,xx-1:xx+2]
    if d[yy,xx]==b.max() and 1500<d[yy,xx]-m<4000:
        for q in (d[yy,xx-6:xx+7],d[yy-6:yy+7,xx]):
            try: p,_=curve_fit(g,np.arange(-6,7),q,[2500,0,1,m]); 
            except Exception: continue
            if abs(p[1])<1: r.append(abs(p[2])*2.355*sc)
print('sky',m,'star FWHM quartiles',np.percentile(r,[10,25,50,75]),len(r))
yi,xi=int(y),int(x); q=d[yi-32:yi+32,xi-32:xi+32][::-1]; Image.fromarray(np.clip((q-m+500)/6000*255,0,255).astype('u1')).resize((640,640),0).save('s3/st.png')
