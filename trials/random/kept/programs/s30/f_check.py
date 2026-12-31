# f_check.py : after the first look: Gaia DR3, 2MASS, AllWISE (IRSA), SkyMapper DR4 (Data Lab), SIMBAD (Harvard), SkyDex; distances over the whole range; true brightness against known kinds
import csv,io,re,numpy as np
from net import get
P={p['n']:p for p in csv.DictReader(open('picks.csv'))}; T=['1','2','3','4']; bad=lambda b:b'value="ERROR"' in b or b'<?xml' in b[:20] or b'<html' in b[:300].lower()
def box(p,s,r='ra',d='dec'): return f"{r} BETWEEN {float(p['ra'])-s/3600/.965:.6f} AND {float(p['ra'])+s/3600/.965:.6f} AND {d} BETWEEN {float(p['dec'])-s/3600:.6f} AND {float(p['dec'])+s/3600:.6f}"
def ask(u,n,rel,q):
    b=get(u,n,release=rel,params=dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',QUERY=q),bad=bad,timeout=110); return None if b is None else b.decode()
w=lambda s,r='ra',d='dec':' OR '.join('('+box(P[t],s,r,d)+')' for t in T); I='https://irsa.ipac.caltech.edu/TAP/sync'
g=ask(I,'gaia.csv','Gaia DR3 source table, copy at IRSA',f"SELECT source_id,ra,dec,parallax,parallax_error,pmra,pmdec,ruwe,phot_g_mean_mag,bp_rp,teff_gspphot,logg_gspphot,phot_variable_flag FROM gaia_dr3_source WHERE {w(2)}"); print(g)
print('2MASS\n',ask(I,'2mass.csv','2MASS point sources',f"SELECT ra,dec,j_m,j_cmsig,h_m,h_cmsig,k_m,k_cmsig,ph_qual FROM fp_psc WHERE {w(2)}"))
print('AllWISE\n',ask(I,'allwise.csv','AllWISE',f"SELECT ra,dec,w1mpro,w1sigmpro,w2mpro,w2sigmpro,cc_flags FROM allwise_p3as_psd WHERE {w(3)}"))
print('SkyMapper DR4\n',ask('https://datalab.noirlab.edu/tap/sync','skymapper.csv','SkyMapper DR4, Data Lab',f"SELECT raj2000,dej2000,u_psf,e_u_psf,v_psf,e_v_psf,g_psf,e_g_psf,r_psf,e_r_psf,i_psf,e_i_psf,z_psf,e_z_psf FROM skymapper_dr4.master WHERE {w(2,'raj2000','dej2000')}"))
for r in csv.DictReader(io.StringIO(g or '')):
    t=min(T,key=lambda t:np.hypot(float(P[t]['ra'])-float(r['ra']),float(P[t]['dec'])-float(r['dec'])))
    if not r['parallax']: print(t,'no parallax'); continue
    p,e,m=float(r['parallax']),float(r['parallax_error']),float(r['phot_g_mean_mag']); pm=np.hypot(float(r['pmra']),float(r['pmdec'])); print('No.',t,f'parallax {p:.3f} +- {e:.3f} ({p/e:.1f} sigma) G {m:.2f} motion {pm:.1f} mas/yr RUWE',r['ruwe'],' '.join(f'[{k:+d}s: '+('none' if p+k*e<=0 else f'{1/(p+k*e):.3f} kpc M_G {m+5*np.log10((p+k*e)/100):.2f} {4.74*pm/(p+k*e):.0f} km/s')+']' for k in(-3,-1,0,1,3)))
b=get('https://simbad.cfa.harvard.edu/simbad/sim-tap/sync','simbad.csv',release='SIMBAD, copy at Harvard',params=dict(request='doQuery',lang='adql',format='csv',query="SELECT main_id,ra,dec,otype,sp_type,nbref FROM basic WHERE CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',91.7855,-15.1970,0.2))=1"),bad=bad)
if b is None: print('SIMBAD NOT CHECKED')
else:
    L=[r for r in csv.DictReader(io.StringIO(b.decode())) if r['ra']]; print('SIMBAD in circle',len(L)); [print('No.',t,[(r['main_id'],r['otype'],r['sp_type'],r['nbref']) for r in L if np.hypot((float(r['ra'])-float(P[t]['ra']))*.965,float(r['dec'])-float(P[t]['dec']))*3600<5]) for t in T]
h=[np.hypot((float(m[1])-91.7855)*.965,float(m[2])+15.197) for m in re.finditer(r'\\?"ra\\?":(-?[\d.]+),\\?"dec\\?":(-?[\d.]+)',open('skydex_home.html').read())]; print('SkyDex positions',len(h),'within 0.5 deg',sum(x<.5 for x in h))
