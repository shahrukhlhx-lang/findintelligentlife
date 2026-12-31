# a_get.py : shot 13 downloads: Gaia DR4 list (G<19 is chosen later; asked is G<19.0) and the Pan-STARRS picture of the field
import sys; sys.path.insert(0,'../s11'); from lib import *; import hips
R,D=271.2712,-7.8492
f=tap(13,GAIA,f"SELECT s.source_id,s.ra,s.dec,s.parallax,s.parallax_error,s.pmra,s.pmra_error,s.pmdec,s.pmdec_error,s.ruwe,s.phot_g_mean_mag,s.bp_rp,s.phot_variable_flag,s.phot_variable_best_class,s.ipd_frac_multi_peak,s.astrometric_excess_noise,s.visibility_periods_used,s.radial_velocity,s.radial_velocity_error,p.phot_g_n_obs,p.phot_g_flux_median,p.phot_g_flux_mad,p.phot_g_abbe_value FROM gaiadr4.gaia_source AS s LEFT JOIN gaiadr4.all_source_photometry AS p ON s.source_id=p.source_id WHERE 1=CONTAINS(POINT(s.ra,s.dec),CIRCLE({R},{D},0.2)) AND s.phot_g_mean_mag<19",'gaia.csv',release='Gaia DR4',timeout=290); print(f and f.stat().st_size)
im=hips.field(13,R,D,'CDS/P/PanSTARRS/DR1/color-i-r-g','field_ps1'); print(im and im.size)
