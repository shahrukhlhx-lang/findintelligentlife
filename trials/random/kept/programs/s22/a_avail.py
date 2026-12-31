# a_avail.py : asks Gaia (ESA) how many objects of DR4 lie in the circle, and looks up which light-curve files hold them (sizes only, from the public file list epsizes.txt)
from fetch import get
R,D=198.6280,8.2451
q=f"SELECT source_id,ra,dec,parallax,parallax_error,pmra,pmdec,ruwe,phot_g_mean_mag,phot_bp_mean_mag,phot_rp_mean_mag FROM gaiadr4.gaia_source WHERE CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{R},{D},0.2017))=1"
b=get('https://gea.esac.esa.int/tap-server/tap/sync','raw/stars.csv','Gaia DR4 gaia_source',dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',QUERY=q),timeout=200)
print((b or b'')[:400].decode()); print((b or b'').count(b'\n')-1,'rows')
