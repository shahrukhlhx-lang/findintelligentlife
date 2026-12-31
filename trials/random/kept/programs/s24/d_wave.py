# d_wave.py : wavelength table and reference pixel of each detector, from the first 29 kB and last 9 kB of one original file each (byte ranges)
import csv,urllib.request; from part import *
done=set()
for r in csv.DictReader(open(H/'cuts.csv')):
    if r['det'] in done or not r['file']: continue
    done.add(r['det']); u=r['url']; n=int(urllib.request.urlopen(urllib.request.Request(u,method='HEAD'),timeout=60).headers['Content-Length'])
    a=get(u,f'raw/wave/{r["det"]}_head.bin','SPHEREx DR1',rng=(0,28799)); b=get(u,f'raw/wave/{r["det"]}_tail.bin','SPHEREx DR1',rng=(n-8640,n-1)); print(r['det'],n,len(a),len(b),b.find(b'XTENSION'))
