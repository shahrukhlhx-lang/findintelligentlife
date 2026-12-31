# Packs the raw photons for the blind question on look 21: everything within 25 arcmin of the drawn place, no cut in energy or quality
import sys,csv,numpy as np
from astropy.io import fits
W=sys.argv[1]; R,D=131.0582,-70.4024
e=fits.open('data/random/s21/raw/em01_129159_020_EventList_c010.fits.gz')[1].data; x=(e['RA']-R)*np.cos(np.radians(D))*3600; y=(e['DEC']-D)*3600; k=np.hypot(x,y)<1500
w=csv.writer(open(W+'/erosita.csv','w')); w.writerow(['ra_deg','dec_deg','energy_keV','time_s','camera','flag','pattern_type','distance_from_camera_axis_x_raw','raw_y'])
for r in e[k]: w.writerow([f"{r['RA']:.5f}",f"{r['DEC']:.5f}",f"{r['PI']/1000:.3f}",f"{r['TIME']:.2f}",r['TM_NR'],r['FLAG'],r['PAT_TYP'],r['RAWX'],r['RAWY']])
h=fits.open('data/random/s21/raw/sw00096652001xpcw3po_cl.evt.gz')[1]; H=h.header; n={H[f'TTYPE{i}']:i for i in range(1,H['TFIELDS']+1)}; g=lambda k,c:H[f'{k}{n[c]}']
u=h.data; dy=(u['Y']-g('TCRPX','Y'))*g('TCDLT','Y'); de=g('TCRVL','Y')+dy; ra=g('TCRVL','X')+(u['X']-g('TCRPX','X'))*g('TCDLT','X')/np.cos(np.radians(de))
w=csv.writer(open(W+'/swift.csv','w')); w.writerow(['ra_deg','dec_deg','energy_keV','time_s','grade']); [w.writerow([f'{a:.5f}',f'{b:.5f}',f'{p/100:.2f}',f'{t:.1f}',q]) for a,b,p,t,q in zip(ra,de,u['PI'],u['TIME'],u['GRADE'])]
print(k.sum(),'eROSITA',len(u),'Swift')
