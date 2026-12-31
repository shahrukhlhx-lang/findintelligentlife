# c_stars.py : star list of the circle from the Heidelberg copy of Gaia DR4
from fetch import get
R,D=198.6280,8.2451
q=f"SELECT source_id,ra,dec,parallax,parallax_error,pmra,pmdec,ruwe,phot_g_mean_mag,phot_bp_mean_mag,phot_rp_mean_mag FROM gaiadr4.gaia_source WHERE 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{R},{D},0.2017))"
b=get('https://gaia.ari.uni-heidelberg.de/tap/sync','raw/stars.csv','Gaia DR4 gaia_source (ARI Heidelberg copy)',dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',MAXREC=20000,QUERY=q),timeout=200)
print((b or b'')[:400].decode()); print((b or b'').count(b'\n')-1,'rows')
