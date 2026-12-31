#!/bin/bash
# gaia.sh "ADQL" out.csv
curl -sSL -m 280 -o "$2" -w "%{http_code} %{size_download}\n" -G https://gea.esac.esa.int/tap-server/tap/sync --data-urlencode REQUEST=doQuery --data-urlencode LANG=ADQL --data-urlencode FORMAT=csv --data-urlencode "QUERY=$1"
