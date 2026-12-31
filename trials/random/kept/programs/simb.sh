#!/bin/bash
# simb.sh ra dec radius_arcsec : SIMBAD over TAP
curl -sSL -m 60 -G https://simbad.cds.unistra.fr/simbad/sim-tap/sync --data-urlencode request=doQuery --data-urlencode lang=adql --data-urlencode format=csv --data-urlencode "query=SELECT main_id,ra,dec,otype,sp_type,rvz_redshift,rvz_radvel,nbref FROM basic WHERE CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',$1,$2,$3/3600.0))=1" | head -${4:-10}
