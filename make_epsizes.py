#!/usr/bin/env python3
"""Makes data/epsizes.txt, the list of file sizes in the public Gaia store that the looks with Gaia light curves need.

    python3 make_epsizes.py

It asks nobody. The programs read each big file from its end, so the last byte they asked for, plus one, is its size. Those bytes stand in addresses.csv.
Only files that we used are in the list, not the whole store. An existing list is not overwritten. Needs only Python 3."""
import csv, pathlib, re, sys
csv.field_size_limit(10 ** 9); here = pathlib.Path(__file__).resolve().parent; out = here / 'data/epsizes.txt'; size = {}
if out.exists(): sys.exit(f'{out} exists: not overwritten')
for r in csv.DictReader((here / 'addresses.csv').open(newline='')):
    m = re.search(r'EpochPhotometry/(data/[^?]*\.parquet)', r['address']); b = re.fullmatch(r'\d+-(\d+)', r['range'])
    if m and b: size[m[1]] = max(size.get(m[1], 0), int(b[1]) + 1)
out.parent.mkdir(exist_ok=True); out.write_text(''.join(f'./{k}\t{size[k]}\n' for k in sorted(size))); print(len(size), 'files in', out)
