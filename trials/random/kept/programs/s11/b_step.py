# b_step.py : is Euclid here (IRSA image list)? Then the Gaia DR4 and Pan-STARRS lists for shot 11
from lib import *
R,D=296.4154,35.3897
f=get(11,'https://irsa.ipac.caltech.edu/SIA','euclid_sia.csv',dict(POS=f'circle {R} {D} 0.2',INSTRUMENT='VIS',RESPONSEFORMAT='CSV'),release='IRSA images, live'); print(f and f.read_text()[:400])
c=f"1=CONTAINS(POINT(s.ra,s.dec),CIRCLE({R},{D},0.2))"
f=tap(11,GAIA,f"SELECT s.source_id,s.ra,s.dec,s.parallax,s.parallax_error,s.pmra,s.pmdec,s.ruwe,s.phot_g_mean_mag,s.bp_rp,s.phot_variable_flag,s.phot_variable_best_class,s.ipd_frac_multi_peak,p.phot_bp_mean_mag,p.phot_rp_mean_mag,p.phot_g_n_obs,p.phot_g_mean_flux_over_error,p.phot_g_flux_median,p.phot_g_flux_mad,p.phot_g_flux_min,p.phot_g_flux_max,p.phot_g_abbe_value,p.phot_g_stetson_index FROM gaiadr4.gaia_source AS s LEFT JOIN gaiadr4.all_source_photometry AS p ON s.source_id=p.source_id WHERE {c}",'gaia.csv',release='Gaia DR4',timeout=280); print(f and f.stat().st_size)
f=tap(11,VIZ,f"SELECT RAJ2000,DEJ2000,objID,Qual,Epoch,gmag,e_gmag,rmag,e_rmag,imag,e_imag,zmag,e_zmag,ymag,rKmag,iKmag,Nd,Ng,Nr,Ni FROM \"II/349/ps1\" WHERE 1=CONTAINS(POINT('ICRS',RAJ2000,DEJ2000),CIRCLE('ICRS',{R},{D},0.205))",'ps1.csv',release='Pan-STARRS DR1 (VizieR II/349)',timeout=280); print(f and f.stat().st_size)
