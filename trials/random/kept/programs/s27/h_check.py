# h_check.py : after the first look: XMM pipeline source list, SIMBAD copy at Harvard, SkyDex
import csv,io,re,numpy as np
from astropy.io import fits
from net import get
b=get('https://heasarc.gsfc.nasa.gov/FTP/xmm/data/rev0/0604810101/PPS/P0604810101EPX000OBSMLI0000.FTZ','xmm_srclist.fits.gz',release='XMM pipeline source list, obs 0604810101')
T=fits.open('raw/xmm_srclist.fits.gz')[1].data; print('pipeline list',len(T)); sep=lambda a,b,c,d:np.hypot((a-c)*np.cos(np.radians(b)),b-d)*3600
S=[r for r in csv.DictReader(open('xsrc.csv')) if r['in_circle']=='True']
q="SELECT main_id,ra,dec,otype,rvz_redshift,nbref FROM basic WHERE CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',123.8805,48.6871,0.2))=1"
s=get('https://simbad.cfa.harvard.edu/simbad/sim-tap/sync','simbad.csv',release='SIMBAD, copy at Harvard',params=dict(request='doQuery',lang='adql',format='csv',query=q)); L=list(csv.DictReader(io.StringIO(s.decode()))) if s else None
print('SIMBAD','NOT CHECKED' if L is None else f'{len(L)} objects in circle')
for r in S:
    a,d=float(r['ra']),float(r['dec']); m=sep(a,d,T['RA'],T['DEC']); j=int(np.argmin(m)); x=[(o['main_id'],o['otype'],round(float(sep(a,d,float(o['ra']),float(o['dec']))),1)) for o in L or [] if o['ra'] and sep(a,d,float(o['ra']),float(o['dec']))<12]
    print(r['id'],r['obs'],'pipeline nearest %.1f arcsec'%m[j],('extent %.1f arcsec, likelihood %.0f'%(T['EP_EXTENT'][j],T['EP_DET_ML'][j]) if m[j]<12 else 'NOT in list'),x)
t=open('skydex_home.html').read(); h=[(round(float(sep(123.8805,48.6871,float(m[1]),float(m[2])))/3600,3)) for m in re.finditer(r'\\?"ra\\?":(-?[\d.]+),\\?"dec\\?":(-?[\d.]+)',t)]; print('SkyDex positions',len(h),'within 0.5 deg',sum(x<.5 for x in h))
