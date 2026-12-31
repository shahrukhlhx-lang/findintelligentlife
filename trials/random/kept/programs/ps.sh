#!/bin/bash
# ps.sh ra dec radius_arcsec : Pan-STARRS DR2 single detections (MAST)
curl -sSL -m 100 -G "https://catalogs.mast.stsci.edu/api/v0.1/panstarrs/dr2/detection.csv" --data-urlencode ra=$1 --data-urlencode dec=$2 --data-urlencode radius=$(python3 -c "print($3/3600)") --data-urlencode "columns=[obsTime,filterID,psfFlux,psfFluxErr,psfQfPerfect,ra,dec]" --data-urlencode pagesize=500
