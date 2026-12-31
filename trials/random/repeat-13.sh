#!/bin/bash
# repeat-13.sh <new empty folder> : repeat test of look 13, from the project folder. No network. Needs data/kept/look-13.tar.gz, trials/random/kept/programs and a Python with trials/random/kept/software.txt (PY=...).
set -eu
T="${1:?new folder}"; [ ! -e "$T" ] || { echo "folder exists" >&2; exit 2; }
R="$PWD"; PY="${PY:-$R/data/random/env/bin/python3}"; mkdir -p "$T/work/data/random"; T="$(cd "$T" && pwd)"; tar -xzf data/kept/look-13.tar.gz -C "$T"
K=trials/random/kept/programs; W="$T/work/data/random"; cp $K/c.py $K/gaiabulk.py "$W/"; cp -R $K/s11 $K/s13 "$W/"
cd "$T/s13"; cp -R gaia.csv field_ps1.jpg raw queries.csv dr3_* 2mass_* ztf_* ps1det_* simbad_* vsx_* vizier_* "$W/s13/"   # raw data only, no results
# data/epsizes.txt (list of file sizes) was not kept: the five lines needed are rebuilt from the kept question log (last byte asked for + 1)
python3 - queries.csv > "$T/work/data/epsizes.txt" <<'P'
import csv,sys,re
t={}
for r in csv.reader(open(sys.argv[1],newline='')):
    m=re.search(r'EpochPhotometry/(data/.*parquet)',r[1])
    if m: t[m[1]]=max(t.get(m[1],0),int(re.search(r'-(\d+)',r[2])[1])+1)
for k in sorted(t): print('./'+k,t[k],sep='\t')
P
cd "$W/s13"; ln -s ../../../data data   # the kept lib.py looks for ./data from the project folder, the others for files beside them
printf '(version 1)\n(allow default)\n(deny network*)\n' > "$T/nonet.sb"
export OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1; run() { nice -n 19 /usr/bin/sandbox-exec -f "$T/nonet.sb" "$PY" "$@"; }
run b_motion.py > b_motion.txt; run ../s11/pages.py 13 picked.csv > pages.txt
for w in motion speed pair chance; do run ../s11/sheet.py 13 271.2712 -7.8492 picked.csv $w look_$w.png; done
run c_numbers.py > c_numbers.txt; run d_checks.py > d_checks.txt; run e_galaxy.py > e_galaxy.txt; run "$R/trials/random/repeat-13-numbers.py" > extra.txt
for f in picked.csv lc.npz motion.png look_motion.png look_speed.png look_pair.png look_chance.png odd3.png; do cmp "$T/s13/$f" $f && echo "$f identical"; done
