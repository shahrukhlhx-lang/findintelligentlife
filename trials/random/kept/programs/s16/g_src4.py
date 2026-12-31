# g_src4.py ra dec radius_deg out.csv : Gaia DR4 source table for a circle, with the column names of DR4 (g_src.py asked for two columns that DR4 no longer has)
from net import *; import sys
ra,de,r,out=sys.argv[1:5]
C='source_id,ra,dec,ra_error,dec_error,parallax,parallax_error,pmra,pmra_error,pmdec,pmdec_error,ruwe,phot_g_mean_mag,phot_bp_mean_mag,phot_rp_mean_mag,bp_rp,phot_g_n_obs,phot_variable_flag,phot_variable_best_class,radial_velocity,radial_velocity_error,astrometric_excess_noise,ipd_frac_multi_peak,unreliable_astrometry,unreliable_g_photometry,blended,classprob_dsc_combmod_galaxy,classprob_dsc_combmod_quasar'
b=get('https://gea.esac.esa.int/tap-server/tap/sync',dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',MAXREC='100000',QUERY=f"SELECT {C} FROM gaiadr4.gaia_source WHERE 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{ra},{de},{r}))"),out,'Gaia DR4','source table',timeout=200)
if b: print(len(b),b.count(b'\n')-1,'rows',b[:1200].decode())
