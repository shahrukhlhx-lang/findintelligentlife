#!/bin/bash
# repeat-28.sh <new folder> : repeat test of look 28, from the project folder. No network. Needs data/kept/look-28.tar.gz, data/kept/shared-26-30.tar.gz, trials/random/kept and a Python with trials/random/kept/software.txt (PY=...).
set -eu
T="${1:?new folder}"; [ ! -e "$T" ] || { echo "folder exists" >&2; exit 2; }
R="$PWD"; PY="${PY:-$R/data/random/env/bin/python}"; K="$R/trials/random/kept"; mkdir -p "$T/kept" "$T/shared" "$T/work"; T="$(cd "$T" && pwd)"; date
echo "== 1. software"; { "$PY" -VV; "$PY" -m pip freeze; } | cmp - "$K/software.txt" && echo "software identical to the list"
echo "== 2. fingerprints"
tar -xzf data/kept/look-28.tar.gz -C "$T/kept"; tar -xzf data/kept/shared-26-30.tar.gz -C "$T/shared"
"$PY" -I - "$R" "$T" <<'P'
import csv,hashlib,pathlib,sys
R,T=map(pathlib.Path,sys.argv[1:]); h=lambda p:hashlib.sha256(p.read_bytes()).hexdigest(); K=R/'trials/random/kept'
L={r['file']:r['sha256'] for r in csv.DictReader(open(K/'files-26-30.csv'))}
print('look-28.tar.gz','same' if h(R/'data/kept/look-28.tar.gz')==L['data/kept/look-28.tar.gz'] else 'DIFFERENT')
have={str(p.relative_to(T/'kept')):h(p) for p in (T/'kept').rglob('*') if p.is_file()}; want={k:v for k,v in L.items() if k.startswith('s28/')}
print('files in the archive',len(have),'in the list',len(want),'same fingerprint',sum(want.get(k)==v for k,v in have.items()),'only on one side',sorted(set(have)^set(want)))
S={r['file']:r['sha256'] for r in csv.DictReader(open(K/'files-shared-26-30.csv'))}; have={str(p.relative_to(T/'shared')):h(p) for p in (T/'shared').rglob('*') if p.is_file()}
print('shared files',len(have),'in the list',len(S),'same',sum(S.get(k)==v for k,v in have.items()),'')
A={l.split()[1]:l.split()[0] for l in open(K/'archives.sha256') if l.strip()}
for n in('look-28.tar.gz','shared-26-30.tar.gz'): print(n,'against archives.sha256:','same' if A.get(n)==h(R/'data/kept'/n) else 'DIFFERENT')
P
diff -r -x __pycache__ "$K/programs/s28" "$T/kept/s28" | grep -v '^Only in .*/kept/s28' || echo "programs in git = programs in the archive"
cp -R "$K/programs/s28" "$T/work/s28"; W="$T/work/s28"; cp -R "$T/kept/s28/raw" "$T/kept/s28/skydex_home.html" "$T/kept/s28/queries.csv" "$W/"   # raw answers only, no results
cd "$W"; printf '(version 1)\n(allow default)\n(deny network*)\n' > "$T/nonet.sb"
export OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
run() { local n="$1"; shift; if nice -n 19 /usr/bin/sandbox-exec -f "$T/nonet.sb" "$PY" -W ignore "$@" > "$n" 2>&1; then echo "$1 runs"; else echo "$1 STOPS: $(tail -1 "$n")"; fi; }
echo "== 3. the look, programs as kept, in the order of the work log"
run a_avail.txt a_avail.py; run b_cols.txt b_cols.py; run c.out c_field.py; run d.out d_cat.py; run d2.out d2_cat.py; run e_pick.txt e_pick.py; run f.out f_cut.py; run g.out g_own.py; run h_eye.txt h_eye.py; run i_check.txt i_check.py; run j_dist.txt j_dist.py
echo "-- the testing agent's own numbers"; run extra.txt "$R/trials/random/repeat-28-numbers.py"
echo "== 4. results against the kept results, byte for byte"
for f in a_avail.txt b_cols.txt picks.csv rated.npz e_pick.txt own.csv eye.csv h_eye.txt i_check.txt j_dist.txt queries.csv colours.png field{1,2,3,4,5,6,7,8,9}.png extremes{1,2,3}.png extremes.png randoms.png; do
  if cmp -s "$T/kept/s28/$f" "$f"; then echo "$f identical"; else echo "$f DIFFERENT"; [ ! -e "$f" ] && echo "   not made" || { case $f in *.txt|*.csv) diff "$T/kept/s28/$f" "$f" | cut -c1-230 | head -12;; esac; }; fi; done
date
