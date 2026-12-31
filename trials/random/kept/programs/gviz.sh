#!/bin/bash
# gviz.sh ra dec radius_arcsec : Gaia DR3 from VizieR
curl -sSL -m 120 -G "https://vizier.cds.unistra.fr/viz-bin/asu-tsv" --data-urlencode "-source=I/355/gaiadr3" --data-urlencode "-c=$1 $2" --data-urlencode "-c.rs=$3" --data-urlencode "-out.max=50000" --data-urlencode "-out=Source,RA_ICRS,DE_ICRS,Plx,e_Plx,pmRA,pmDE,RUWE,Gmag,BP-RP,VarFlag,RV,e_RV,Teff,logg" | grep -v '^#' | grep -v '^$'
