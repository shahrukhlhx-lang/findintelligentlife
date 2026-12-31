#!/usr/bin/env python3
"""python3 compare.py 13: your files in data/random/s13 against our list of names and fingerprints. Changes nothing."""
import collections, csv, hashlib, pathlib, sys
if len(sys.argv) != 2 or not sys.argv[1].isdigit(): sys.exit(__doc__)
here = pathlib.Path(__file__).resolve().parent; look = f's{int(sys.argv[1])}/'; kind = collections.defaultdict(list)
for t in sorted((here / 'trials/random/kept').glob('files-[0-9]*.csv')):
    for r in csv.DictReader(t.open(newline='')):
        if r['file'].startswith(look):
            f = here / 'data/random' / r['file']; kind['missing' if not f.exists() else 'same' if hashlib.sha256(f.read_bytes()).hexdigest() == r['sha256'] else 'different'].append(r['file'])
if not kind: sys.exit('no list for this look')
for k in ('same', 'different', 'missing'): print(k, len(kind[k]), '' if k == 'same' else ' '.join(kind[k]))
