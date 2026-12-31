#!/bin/bash
# lc.sh <idfile> <outdir>: Gaia DR4 epoch photometry, 25 per request
mkdir -p "$2"; cd "$2"; split -l 25 "$1" q_
for c in q_*; do IDS=$(sed 's/^/Gaia DR4 /' $c | paste -sd, -)
 for t in 1 2 3; do R=$(curl -sS -m 400 -o r_$c -w "%{http_code} %{content_type} %{size_download} %{time_total}" -G "https://gea.esac.esa.int/data-server/data" --data-urlencode "RETRIEVAL_TYPE=EPOCH_PHOTOMETRY" --data-urlencode "FORMAT=csv" --data-urlencode "ID=$IDS"); echo "$c $R"; [[ "$R" == 200* ]] && break; head -c 200 r_$c; sleep 5; done; rm $c; done
