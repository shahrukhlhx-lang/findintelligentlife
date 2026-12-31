#!/bin/bash
# repeat-17.sh <new folder> : repeat test of look 17, from the project folder. No network. Needs data/kept/look-17.tar.gz, data/kept/shared-16-20.tar.gz, trials/random/kept and a Python with trials/random/kept/software.txt (PY=...).
set -eu
T="${1:?new folder}"; [ ! -e "$T" ] || { echo "folder exists" >&2; exit 2; }
R="$PWD"; PY="${PY:-$R/data/random/env/bin/python}"; K="$R/trials/random/kept"; mkdir -p "$T/kept" "$T/shared" "$T/work"; T="$(cd "$T" && pwd)"; date
echo "== 1. software"; { "$PY" -VV; "$PY" -m pip freeze; } | cmp - "$K/software.txt" && echo "software identical to the list"
echo "== 2. fingerprints"
tar -xzf data/kept/look-17.tar.gz -C "$T/kept"; tar -xzf data/kept/shared-16-20.tar.gz -C "$T/shared"
"$PY" -I - "$R" "$T" <<'P'
import csv,hashlib,pathlib,sys
R,T=map(pathlib.Path,sys.argv[1:]); h=lambda p:hashlib.sha256(p.read_bytes()).hexdigest(); K=R/'trials/random/kept'
L={r['file']:r['sha256'] for r in csv.DictReader(open(K/'files-16-20.csv'))}
print('look-17.tar.gz','same' if h(R/'data/kept/look-17.tar.gz')==L['data/kept/look-17.tar.gz'] else 'DIFFERENT')
have={str(p.relative_to(T/'kept')):h(p) for p in (T/'kept').rglob('*') if p.is_file()}; want={k:v for k,v in L.items() if k.startswith('s17/')}
print('files in the archive',len(have),'in the list',len(want),'same fingerprint',sum(want.get(k)==v for k,v in have.items()),'only on one side',sorted(set(have)^set(want)))
S={r['file']:r['sha256'] for r in csv.DictReader(open(K/'files-shared-16-20.csv'))}; have={str(p.relative_to(T/'shared')):h(p) for p in (T/'shared').rglob('*') if p.is_file()}
print('shared files',len(have),'in the list',len(S),'same',sum(S.get(k)==v for k,v in have.items()),'| fingerprint of shared-16-20.tar.gz itself:','in the list' if any('tar.gz' in k for k in S) else 'NOT KEPT')
P
diff -r -x __pycache__ "$K/programs/s17" "$T/kept/s17" | grep -v '^Only in .*/kept/s17' || echo "programs in git = programs in the archive"
cp -R "$K/programs/s17" "$T/work/s17"; W="$T/work/s17"; cp -R "$T/kept/s17/raw" "$T/kept/s17/skydex" "$T/kept/s17/queries.csv" "$W/"   # raw answers only, no results
cd "$W"; printf '(version 1)\n(allow default)\n(deny network*)\n' > "$T/nonet.sb"
export OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1; run() { nice -n 19 /usr/bin/sandbox-exec -f "$T/nonet.sb" "$PY" -W ignore "$@"; }
echo "== 3. as kept"; run a1_list.py > a1.txt
run a2_get.py > a2-as-kept.txt 2>&1 && echo "a2_get.py runs as kept" || { echo "a2_get.py STOPS as kept:"; tail -1 a2-as-kept.txt; }
echo "== 4. repair: a2_get.py asks IRSA for the size of each star list; here the size of the kept file is given instead"
run - > a2.txt <<'P'
import urllib.request,pathlib,runpy,re,sys
sys.path.insert(0,'.')
class A:
    def __init__(s,n): s.headers={'Content-Length':str(n)}
def size(q,timeout=0):
    assert q.get_method()=='HEAD',q.full_url
    return A(pathlib.Path('raw/cat/'+re.search(r'ztf_(\d+)_',q.full_url)[1]+'.fits').stat().st_size)
urllib.request.urlopen=size; runpy.run_path('a2_get.py',run_name='__main__')
P
echo "== 5. the look"
run g_src.py 129.5285 34.7125 0.2 raw/gaia_dr3.csv > g_src.txt
run a3_move.py > a3.txt; run a4_more.py > a4.txt
for w in passing motion random; do run a5_pics.py $w; done > a5.txt; run a6_band.py > a6.txt; run a7_lc.py > a7.txt 2>&1
run b1_band.py > b1.txt 2>&1; run b2_second.py > b2.txt
run b1b_second.py star2 129.42233 34.81673 > b1b.txt 2>&1; run lists.py star2 129.42233 34.81673 5 > lists_star2.txt 2>&1; run lists.py band 129.667 34.586 40 > lists_band.txt 2>&1
run "$R/trials/random/repeat-17-numbers.py" > extra.txt
echo "== 6. results against the kept results, byte for byte"
for f in epochs.json stars.csv pick.json passing.json curves.npz a3.txt a4.txt a6.txt a7.txt b1.txt a3.png a5_passing.png a5_motion.png a5_random.png a6_band.png a7_lc.png b2_band_second.png; do
  if cmp -s "$T/kept/s17/$f" "$f"; then echo "$f identical"; elif [ "${f##*.}" = txt ] && diff <(grep -v '^MB' "$T/kept/s17/$f") <(grep -v '^MB' "$f") > /dev/null; then echo "$f identical but for the last line (MB loaded by all five looks)"; else echo "$f DIFFERENT"; fi; done
date
