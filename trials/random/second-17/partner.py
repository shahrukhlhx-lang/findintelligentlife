# Look 17, grey band: is there a bright star in the same rows, or at the mirrored place of another quadrant of chip 9? Reads only the headers (first 60 kB) of the four quadrants of one exposure with the band, and bright stars from Gaia DR3 (copy at IRSA; ESA answered 503).
import urllib.request,urllib.parse,csv,io,time,numpy as np
from astropy.io import fits; from astropy.wcs import WCS
B='https://irsa.ipac.caltech.edu/ibe/data/ztf/products/sci/2019/0425/152326/ztf_20190425152326_000664_zr_c09_o_q%d_sciimg.fits'
W={}
for q in (1,2,3,4):
    r=urllib.request.Request(B%q,headers={'Range':'bytes=0-60479'}); b=urllib.request.urlopen(r,timeout=90).read(60480); h=fits.Header.fromstring(b.decode('latin1').split('END'+' '*77)[0]); W[q]=(WCS(h),h['NAXIS1'],h['NAXIS2']); print('q',q,'centre',[round(float(v),3) for v in W[q][0].all_pix2world(h['NAXIS1']/2,h['NAXIS2']/2,0)]); time.sleep(2)
bx,by=W[1][0].all_world2pix(129.6660,34.5860,0); nx,ny=W[1][1:]; print('band starts near x %.0f y %.0f of %d x %d'%(bx,by,nx,ny))
c=np.mean([W[q][0].all_pix2world(nx/2,ny/2,0) for q in W],0); Q="SELECT source_id,ra,dec,phot_g_mean_mag,phot_rp_mean_mag FROM gaia_dr3_source WHERE phot_g_mean_mag<11.5 AND 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',%.4f,%.4f,1.4))"%tuple(c)
t=urllib.request.urlopen('https://irsa.ipac.caltech.edu/TAP/sync?'+urllib.parse.urlencode(dict(FORMAT='csv',QUERY=Q)),timeout=120).read().decode(); G=list(csv.DictReader(io.StringIO(t))); print('bright stars',len(G)); R=[]
for g in G:
    for q,(w,X,Y) in W.items():
        x,y=w.all_world2pix(float(g['ra']),float(g['dec']),0,quiet=True)
        if not(0<=x<X and 0<=y<Y): continue
        for n,(mx,my) in {'same place':(bx,by),'mirrored in x':(X-1-bx,by),'mirrored in y':(bx,Y-1-by),'mirrored in both':(X-1-bx,Y-1-by)}.items():
            R.append((abs(y-my),abs(x-mx),q,n,round(float(x)),round(float(y)),round(float(g['phot_g_mean_mag']),2),g['source_id']))
print('stars with the row within 6 pixels and any column:'); [print('  ',[*map(lambda v:round(float(v),1),r[:2])],*r[2:]) for r in sorted(R,key=lambda r:r[6]) if r[0]<6][:12]
print('nearest to a mirrored place:'); [print('  %.0f pixels'%np.hypot(*r[:2]),*r[2:]) for r in sorted(R,key=lambda r:np.hypot(*r[:2]))[:8]]
print('chance: pairs tried',len(R),'expected within 60 pixels %.2f'%(len(R)*np.pi*60**2/(nx*ny)))
