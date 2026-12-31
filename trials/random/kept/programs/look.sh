#!/bin/bash
# look.sh ra dec radius_arcsec : VSX, VizieR (Harvard mirror: every catalogue at the place), NED. SIMBAD was down.
r=$1; d=$2; s=${3:-10}; V=https://vizier.cds.unistra.fr/viz-bin/asu-tsv
c="$r$(python3 -c "print('%+f'%float('$d'))" | sed 's/+/%2B/')"
echo "SIMBAD: $(curl -sS -m 30 -o /dev/null -w '%{http_code}' "https://simbad.cds.unistra.fr/simbad/sim-coo?Coord=$c&Radius=$s&Radius.unit=arcsec&output.format=ASCII")"
echo "VSX: $(curl -sSL -m 40 "https://vsx.aavso.org/index.php?view=api.list&ra=$r&dec=$d&radius=$(python3 -c "print($s/3600)")&format=json" | head -c 400)"
curl -sSL -m 80 "$V?-source=&-c=$c&-c.rs=$s&-out.max=3&-out.form=mini" > /tmp/vz.$$ ; echo "VizieR catalogues: $(grep -c '^#RESOURCE\|^#Name' /tmp/vz.$$)"; awk '/^#Title:/{t=$0} /^#Name:/{n=$2} /^#Table/{print $2": "t}' /tmp/vz.$$ | sort -u | grep -vE "^(II_|I_|IV_3)" | cut -c1-130; rm /tmp/vz.$$
echo "NED: $(curl -sS -m 60 -G https://ned.ipac.caltech.edu/tap/sync --data-urlencode REQUEST=doQuery --data-urlencode LANG=ADQL --data-urlencode FORMAT=csv --data-urlencode "QUERY=SELECT prefname,ra,dec,z FROM NEDTAP.objdir WHERE CONTAINS(POINT('J2000',ra,dec),CIRCLE('J2000',$r,$d,$(python3 -c "print($s/3600)")))=1" | tail -n +2 | tr '\n' ';' | cut -c1-500)"
