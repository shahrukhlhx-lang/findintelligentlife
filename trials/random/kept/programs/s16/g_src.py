# g_src.py ra dec radius_deg out.csv : Gaia DR4 source table for a circle (ESA archive), else DR3 (ESA), else DR3 at Heidelberg (GAVO)
from net import *; import sys
ra,de,r,out=sys.argv[1:5]
C='source_id,ra,dec,ra_error,dec_error,parallax,parallax_error,pmra,pmra_error,pmdec,pmdec_error,ruwe,phot_g_mean_mag,phot_bp_mean_mag,phot_rp_mean_mag,bp_rp,phot_bp_rp_excess_factor,phot_variable_flag,radial_velocity,radial_velocity_error,astrometric_excess_noise_sig,ipd_frac_multi_peak'
W=f"WHERE 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{ra},{de},{r}))"
for url,rel,tab in(('https://gea.esac.esa.int/tap-server/tap/sync','Gaia DR4','gaiadr4.gaia_source'),('https://gea.esac.esa.int/tap-server/tap/sync','Gaia DR3','gaiadr3.gaia_source'),('https://dc.g-vo.org/tap/sync','Gaia DR3 (GAVO)','gaia.dr3lite')):
    c=C if 'lite' not in tab else 'source_id,ra,dec,ra_error,dec_error,parallax,parallax_error,pmra,pmra_error,pmdec,pmdec_error,ruwe,phot_g_mean_mag,phot_bp_mean_mag,phot_rp_mean_mag,radial_velocity,radial_velocity_error'
    b=get(url,dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',MAXREC='100000',QUERY=f'SELECT {c} FROM {tab} {W}'),out,rel,'source table',timeout=200)
    if b: print(rel,len(b),b[:400].decode(),b.count(b'\n')-1,'rows'); break
