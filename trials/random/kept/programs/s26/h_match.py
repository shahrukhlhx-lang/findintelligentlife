# h_match.py : matches the 7 VLASS sources to RACS (8 arcsec), Pan-STARRS answers, SIMBAD (Harvard copy), SkyDex (kept offline copy of 30 Dec 2026)
import csv,re,numpy as np
from net import get
S={r['id']:(float(r['ra']),float(r['dec'])) for r in csv.DictReader(open('sources.csv'))}
sep=lambda a,b,c,d:np.hypot((a-c)*np.cos(np.radians(b)),b-d)*3600
for t in('racs_low2_v02','racs_mid_sources_v01','racs_high_sources_v01'):
    for i,p in S.items():
        m=[(sep(*p,float(r['ra']),float(r['dec'])),r['peak_flux'],r['total_flux'],r['e_total_flux']) for r in csv.DictReader(open(f'raw/{t}.csv'))]; m=min(m); print(t,'src',i,'nearest %.1f arcsec'%m[0],('flux %.2f +- %.2f mJy'%(float(m[2]),float(m[3])) if m[0]<8 else 'no match'))
q="SELECT main_id,ra,dec,otype,rvz_redshift,nbref FROM basic WHERE CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',313.9901,10.1302,0.2))=1"
b=get('https://simbad.cfa.harvard.edu/simbad/sim-tap/sync','simbad.csv',release='SIMBAD, copy at Harvard',params=dict(request='doQuery',lang='adql',format='csv',query=q))
if b is None: print('SIMBAD: NOT CHECKED')
else:
    L=list(csv.DictReader(b.decode().splitlines())); print('SIMBAD objects in circle',len(L))
    for i,p in S.items():
        for r in L:
            if r['ra'] and (s:=sep(*p,float(r['ra']),float(r['dec'])))<10: print('src',i,r['main_id'],r['otype'],r['rvz_redshift'],r['nbref'],'%.1f arcsec'%s)
t=open('skydex_home.html').read(); n=0;h=[]
for m in re.finditer(r'\\?"ra\\?":(-?[\d.]+),\\?"dec\\?":(-?[\d.]+)',t):
    n+=1; s=sep(313.9901,10.1302,float(m[1]),float(m[2]))/3600
    if s<.5: h.append((round(s,3),m[1],m[2]))
print('SkyDex positions',n,'within 0.5 deg:',sorted(h)[:5])
