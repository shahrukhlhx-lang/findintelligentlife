#!/bin/bash
# viz.sh catalogue ra dec radius_arcsec : one VizieR catalogue, all columns
curl -sSL -m 60 -G "https://vizier.cds.unistra.fr/viz-bin/asu-tsv" --data-urlencode "-source=$1" --data-urlencode "-c=$2 $3" --data-urlencode "-c.rs=$4" --data-urlencode "-out.max=5" --data-urlencode "-out.all" | grep -v '^#' | grep -v '^$' | cut -c1-600 | head -8
