#!/bin/bash
# setup.sh <new folder> : copies the untouched input and the unchanged programs of looks 13, 19, 22, 24, 30 there. Then: WORK=<that folder> for inject.py test
set -euo pipefail; W="${1:?folder}"; R="$(cd "$(dirname "$0")/../.." && pwd)/data/random"; mkdir -p "$W"/{s11,s13,s19/raw,s22,s24/raw,s30/raw}
cp "$R/c.py" "$W/"; cp "$R/s11/bulk.py" "$W/s11/"; cp "$R"/s13/{b_motion.py,gaia.csv} "$W/s13/"; cp "$R/s19/a1_shapes.py" "$W/s19/"; cp "$R"/s19/raw/{gaia_dr4.csv,lc.npz} "$W/s19/raw/"
cp "$R"/s22/{f_look.py,stars.csv,lc.npz} "$W/s22/"; cp "$R/s30/b_pick.py" "$W/s30/"; cp "$R/s30/raw/ps1_mean.csv" "$W/s30/raw/"; cp "$R"/s24/{e_measure.py,cuts.csv} "$W/s24/"; cp "$R/s24/raw/allwise.csv" "$W/s24/raw/"; cp -R "$R/s24/raw/cut" "$R/s24/raw/wave" "$W/s24/raw/"; chmod -R u+w "$W"
