# i_check.py : after the first look: median brightness of DECaPS for the 5 wrong ones, Gaia DR3 (IRSA copy), SkyMapper DR4 and NSC DR2 (Data Lab), SIMBAD (Harvard), SkyDex
import csv,io,re,numpy as np
from net import get
P={p['n']:p for p in csv.DictReader(open('picks.csv'))}; T=['23','24','25','2','8','11','14','18']; bad=lambda b:b'value="ERROR"' in b or b'<html' in b[:300].lower() or b'<?xml' in b[:20]
DL='https://datalab.noirlab.edu/tap/sync'; box=lambda p,s=2.5:f"ra BETWEEN {float(p['ra'])-s/3600/.667:.6f} AND {float(p['ra'])+s/3600/.667:.6f} AND dec BETWEEN {float(p['dec'])-s/3600:.6f} AND {float(p['dec'])+s/3600:.6f}"
def ask(u,n,rel,q): 
    b=get(u,n,release=rel,params=dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',QUERY=q),bad=bad,timeout=100); return None if b is None else b.decode()
ids=','.join(P[t]['obj_id'] for t in T); print('DECaPS medians\n',ask(DL,'medians.csv','DECaPS DR2, Data Lab',f"SELECT ra,dec,mean_mag_r,median_mag_r,mean_mag_z,median_mag_z,mean_mag_g,median_mag_g FROM decaps_dr2.object WHERE obj_id IN ({ids})"))
w=' OR '.join('('+box(P[t],1.5)+')' for t in T)
print('Gaia DR3\n',ask('https://irsa.ipac.caltech.edu/TAP/sync','gaia.csv','Gaia DR3 source table, copy at IRSA',f"SELECT source_id,ra,dec,parallax,parallax_error,pmra,pmra_error,pmdec,pmdec_error,ruwe,phot_g_mean_mag,bp_rp,phot_variable_flag FROM gaia_dr3_source WHERE {w}"))
print('SkyMapper DR4\n',ask(DL,'skymapper.csv','SkyMapper DR4, Data Lab',f"SELECT raj2000,dej2000,u_psf,e_u_psf,v_psf,e_v_psf,g_psf,e_g_psf,r_psf,e_r_psf,i_psf,e_i_psf,z_psf,e_z_psf FROM skymapper_dr4.master WHERE {w.replace('ra BETWEEN','raj2000 BETWEEN').replace('dec BETWEEN','dej2000 BETWEEN')}"))
b=get('https://simbad.cfa.harvard.edu/simbad/sim-tap/sync','simbad.csv',release='SIMBAD, copy at Harvard',params=dict(request='doQuery',lang='adql',format='csv',query="SELECT main_id,ra,dec,otype,sp_type,nbref FROM basic WHERE CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',265.2357,-48.1063,0.2))=1"),bad=bad)
if b is None: print('SIMBAD NOT CHECKED')
else:
    L=[r for r in csv.DictReader(io.StringIO(b.decode())) if r['ra']]; print('SIMBAD in circle',len(L)); 
    for t in T: print(t,[(r['main_id'],r['otype'],r['sp_type']) for r in L if np.hypot((float(r['ra'])-float(P[t]['ra']))*.667,float(r['dec'])-float(P[t]['dec']))*3600<5])
h=[np.hypot((float(m[1])-265.2357)*.668,float(m[2])+48.1063) for m in re.finditer(r'\\?"ra\\?":(-?[\d.]+),\\?"dec\\?":(-?[\d.]+)',open('skydex_home.html').read())]; print('SkyDex positions',len(h),'within 0.5 deg',sum(x<.5 for x in h))
