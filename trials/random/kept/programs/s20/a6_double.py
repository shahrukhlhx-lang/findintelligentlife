# a6_double.py : odd thing 1 and 2 measured in the RACS pictures: peaks, distance, direction, brightness ratio; component lists
import csv,numpy as np; from astropy.io import fits; from astropy.wcs import WCS; from scipy.ndimage import maximum_filter
RA,DE=133.2725,-55.0875; cd=np.cos(np.radians(DE))
for l in('low','mid'):
    h=fits.open(f'raw/racs_{l}.fits')[0]; im=h.data.astype(float)*1000; s=1.4826*np.median(abs(im-np.median(im))); w=WCS(h.header); m=(im==maximum_filter(im,5))&(im>4*s); P=[]
    for y,x in np.argwhere(m):
        r,d=w.all_pix2world(x,y,0)
        if np.hypot((r-RA)*cd,d-DE)*3600<45: P.append((float(im[y,x]),float(r),float(d)))
    P.sort(reverse=True); print(l,'noise %.2f'%s,[('%.2f mJy'%a,round(r,5),round(d,5)) for a,r,d in P])
    if len(P)>1: a,b=P[:2]; dx,dy=(b[1]-a[1])*cd*3600,(b[2]-a[2])*3600; X,Y=w.all_world2pix((a[1]+b[1])/2,(a[2]+b[2])/2,0); print('   distance %.0f arcsec, direction %.0f degrees (north through east), ratio %.2f, light in the middle %.2f mJy'%(np.hypot(dx,dy),np.degrees(np.arctan2(dx,dy)),b[0]/a[0],im[int(round(float(Y))),int(round(float(X)))]))
    x,y=w.all_world2pix(133.42187,-55.23751,0); B=im[int(y)-4:int(y)+6,int(x)-4:int(x)+6]; print('   place 11: highest within about 12 arcsec %.2f mJy, %.1f noise'%(B.max(),B.max()/s))
for f in('racs_mid_components_v01','racs_high_components_v01','racs_low2_v02'):
    print(f); [print('   %.5f %.5f peak %s total %s size %s x %s'%(float(q['ra']),float(q['dec']),q['peak_flux'][:5],q['total_flux'][:5],q['maj_axis'][:5],q['min_axis'][:5])) for q in csv.DictReader(open(f'raw/{f}.csv')) if np.hypot((float(q['ra'])-RA)*cd,float(q['dec'])-DE)*3600<45]
