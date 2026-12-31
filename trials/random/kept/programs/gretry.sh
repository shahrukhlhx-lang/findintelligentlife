#!/bin/bash
# gretry.sh "ADQL" out.csv tries : asks Gaia again until it answers
for i in $(seq 1 ${3:-8}); do R=$(./gaia.sh "$1" "$2"); echo "$R"; [[ "$R" == 200* ]] && exit 0; sleep 12; done; exit 1
