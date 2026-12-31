# z_sha.py : size and SHA-256 of every raw file, and the sum of all downloads
import hashlib,pathlib,csv
H=pathlib.Path(__file__).parent
with open(H/'raw.sha256','w') as o: [o.write(hashlib.sha256(f.read_bytes()).hexdigest()+f'  {f.relative_to(H)} {f.stat().st_size}\n') for f in sorted(x for x in (H/'raw').rglob('*') if x.is_file())]
for d in sorted(H.parent.glob('s2[1-5]')):
    if (d/'queries.csv').exists(): print(d.name,sum(int(r['bytes'] or 0) for r in csv.DictReader(open(d/'queries.csv')))/1e6,'MB')
