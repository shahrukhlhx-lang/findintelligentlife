#!/bin/bash
# ned.sh ra dec radius_arcsec : NED objects and type
curl -sS -m 60 -G https://ned.ipac.caltech.edu/tap/sync --data-urlencode REQUEST=doQuery --data-urlencode LANG=ADQL --data-urlencode FORMAT=csv --data-urlencode "QUERY=SELECT prefname,ra,dec,z FROM NEDTAP.objdir WHERE CONTAINS(POINT('J2000',ra,dec),CIRCLE('J2000',$1,$2,$3/3600.0))=1" | head -8
