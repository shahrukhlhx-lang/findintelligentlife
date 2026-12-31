# Test of the edge idea: place of the two stars (G 10.32 and 10.48, same row as the band) on the chip in every kept exposure of field 664, against the strength of the band.
# The band is measured as the brightest 5-row strip along the row of the band, minus the sky, over its error (own measurement, not Codex's).
import glob,re,csv,numpy as np
from astropy.io import fits; from astropy.wcs import WCS
import json,urllib.request,urllib.parse,io
S={}
t=urllib.request.urlopen('https://irsa.ipac.caltech.edu/TAP/sync?'+urllib.parse.urlencode(dict(FORMAT='csv',QUERY="SELECT source_id,ra,dec,phot_g_mean_mag FROM gaia_dr3_source WHERE source_id IN (711405330504944000,711405330504943744)")),timeout=120).read().decode()
for r in csv.DictReader(io.StringIO(t)): S[r['source_id']]=(float(r['ra']),float(r['dec'])); print(r)
out=[]
for f in sorted(glob.glob('data/random/s17/raw/band/*_000664_*_c09_o_q1_*.fits')):
    h=fits.open(f)[0]; im=h.data.astype(float); w=WCS(h.header); ox=1536.5-h.header['CRPIX1']; oy=1540.5-h.header['CRPIX2']   # shift from cut-out to whole quadrant
    bx,by=[float(v) for v in w.all_world2pix(129.6655,34.5860,0)]; yy,xx=np.indices(im.shape); B=(abs(yy-by)<=2)&(xx>bx)&(xx<bx+35); K=(abs(yy-by)>10)&(abs(yy-by)<22)&(xx>bx)&(xx<bx+35)
    q=1.4826*np.median(abs(im[K]-np.median(im[K]))); v=np.median(im[B])-np.median(im[K]); s=v/(1.25*q*np.sqrt(1/B.sum()+1/K.sum()))
    st=[w.all_world2pix(*S[k],0) for k in S]; X=[float(a[0])+ox for a in st]; Y=[float(a[1])+oy for a in st]; m=re.search(r'ztf_(\d{8})(\d{6})_\d+_(z.)',f); out.append((X[0],X[1],Y[0]-(by+oy),bx+ox,by+oy,round(v,1),round(s,1),m[1],m[3],h.header['SEEING']))
out.sort(); print('star1_x  star2_x  row difference  band_x  band_y  counts  errors  date filter seeing')
for o in out: print('%8.1f %8.1f %6.1f %8.1f %8.1f %7.1f %6.1f'%o[:7],*o[7:],'  <== BAND' if o[6]>7 else '')
