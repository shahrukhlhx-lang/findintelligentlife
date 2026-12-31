#!/bin/bash
# repeat-21.sh <new folder> : repeat test of look 21, from the project folder. No network. Needs data/kept/look-21.tar.gz, data/kept/shared-21-25.tar.gz, trials/random/kept and a Python with trials/random/kept/software.txt (PY=...).
set -eu
T="${1:?new folder}"; [ ! -e "$T" ] || { echo "folder exists" >&2; exit 2; }
R="$PWD"; PY="${PY:-$R/data/random/env/bin/python}"; K="$R/trials/random/kept"; mkdir -p "$T/kept" "$T/shared" "$T/work"; T="$(cd "$T" && pwd)"; date
echo "== 1. software"; { "$PY" -VV; "$PY" -m pip freeze; } | cmp - "$K/software.txt" && echo "software identical to the list"
echo "== 2. fingerprints"
tar -xzf data/kept/look-21.tar.gz -C "$T/kept"; tar -xzf data/kept/shared-21-25.tar.gz -C "$T/shared"
"$PY" -I - "$R" "$T" <<'P'
import csv,hashlib,pathlib,sys
R,T=map(pathlib.Path,sys.argv[1:]); h=lambda p:hashlib.sha256(p.read_bytes()).hexdigest(); K=R/'trials/random/kept'
L={r['file']:r['sha256'] for r in csv.DictReader(open(K/'files-21-25.csv'))}
print('look-21.tar.gz','same' if h(R/'data/kept/look-21.tar.gz')==L['data/kept/look-21.tar.gz'] else 'DIFFERENT')
have={str(p.relative_to(T/'kept')):h(p) for p in (T/'kept').rglob('*') if p.is_file()}; want={k:v for k,v in L.items() if k.startswith('s21/')}
print('files in the archive',len(have),'in the list',len(want),'same fingerprint',sum(want.get(k)==v for k,v in have.items()),'only on one side',sorted(set(have)^set(want)))
S={r['file']:r['sha256'] for r in csv.DictReader(open(K/'files-shared-21-25.csv'))}; have={str(p.relative_to(T/'shared')):h(p) for p in (T/'shared').rglob('*') if p.is_file()}
print('shared files',len(have),'in the list',len(S),'same',sum(S.get(k)==v for k,v in have.items()),'| fingerprint of shared-21-25.tar.gz itself:','in a list' if any('shared-21-25.tar.gz' in k for k in {**S,**L}) else 'NOT KEPT')
P
diff -r -x __pycache__ "$K/programs/s21" "$T/kept/s21" | grep -v '^Only in .*/kept/s21' || echo "programs in git = programs in the archive"
cp -R "$K/programs/s21" "$T/work/s21"; W="$T/work/s21"; cp -R "$T/kept/s21/raw" "$T/kept/s21/skydex_home.html" "$T/kept/s21/queries.csv" "$W/"   # raw answers only, no results
cd "$W"; printf '(version 1)\n(allow default)\n(deny network*)\n' > "$T/nonet.sb"
export OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
run() { local n="$1"; shift; if nice -n 19 /usr/bin/sandbox-exec -f "$T/nonet.sb" "$PY" -W ignore "$@" > "$n" 2>&1; then echo "$1 runs"; else echo "$1 STOPS: $(tail -1 "$n")"; fi; }
echo "== 3. the look, programs as kept, in the order of the work log"
run a.out a_avail.py; run b.out b_avail.py; run c.out c_tile.py; run d.out d_dir.py; run e.out e_events.py; run f.out f_blobs.py; run g_glow.txt g_glow.py; run h_excess.txt h_excess.py
run j.out j_lists.py; run i.out i_swift.py; run k.out k_swift.py; run l.out l_optical.py; run lists_glow.txt lists.py 131.2662 -70.4793 200 glow; run m_match.txt m_match.py; run n_rest.txt n_rest.py; run o.out o_ned.py; run p.out p_dist.py; run z.out z_sha.py
echo "-- the testing agent's own numbers"; run extra.txt "$R/trials/random/repeat-21-numbers.py"
echo "== 4. results against the kept results, byte for byte"
for f in field.npz blobs.csv cuts.csv g_glow.txt h_excess.txt m_match.txt n_rest.txt lists_glow.txt raw.sha256 pic_field.png pic_cuts.png pic_glow.png pic_swift.png pic_optical.png; do
  if cmp -s "$T/kept/s21/$f" "$f"; then echo "$f identical"; else echo "$f DIFFERENT"; diff <(grep -av '^http' "$T/kept/s21/$f") <(grep -av '^http' "$f") > /dev/null && echo "   the same without the error lines of the servers" || true; fi; done
date
