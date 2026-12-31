# The author's own download of the DECam pictures (31 December 2026) against ours: same numbers? And where does our star lie on the chips we did not have?
import csv,pathlib,warnings,numpy as np
from astropy.io import fits; from astropy.wcs import WCS
warnings.filterwarnings('ignore'); R=pathlib.Path(__file__).resolve().parents[2]/'data/candidates/pair'; Q=R/'second-download'; same=dif=0
for r in csv.DictReader(open(Q/'manifest.csv')):
    if r['status']!='downloaded' or r['prod_type']!='image': continue
    f=Q/'fits'/r['filename']; o=R/'decam'/(r['md5sum']+'.fits'); h=fits.open(f)[1]
    if o.exists():
        g=fits.open(o)[1]
        if np.array_equal(g.data,h.data) and g.header['CRVAL1']==h.header['CRVAL1']: same+=1
        else: dif+=1; print('differs',r['filename'])
    else:
        x,y=WCS(h.header).all_world2pix(139.95098,-15.71917,0); ny,nx=h.data.shape; print(r['date_obs'][:16],r['filename'],'star at',round(float(x)),round(float(y)),'of',nx,ny,'distance to edge',round(float(min(x,y,nx-x,ny-y))))
print('same',same,'different',dif)
