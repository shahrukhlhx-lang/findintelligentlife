#!/bin/bash
# ztf.sh ra dec : ZTF light-curve summary per filter (IRSA)
curl -sS -m 170 "https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves?POS=CIRCLE%20$1%20$2%200.0005&FORMAT=CSV&BAD_CATFLAGS_MASK=32768" > ${3:-/tmp/ztf.csv}
python3 - ${3:-/tmp/ztf.csv} <<'P'
import csv,sys,statistics as s
r=list(csv.DictReader(open(sys.argv[1]))); g={}
for x in r: g.setdefault((x['oid'],x['filtercode']),[]).append((float(x['hjd']),float(x['mag']),float(x['magerr'])))
for k,v in g.items():
    m=sorted(a[1] for a in v); n=len(m); print('ZTF',k,'n',n,'med %.3f'%s.median(m),'p5-p95 %.3f'%(m[int(.95*(n-1))]-m[int(.05*n)]),'err %.3f'%s.median(a[2] for a in v),'min %.2f max %.2f'%(m[0],m[-1]))
if not r: print('ZTF none',open(sys.argv[1]).read()[:200])
P
