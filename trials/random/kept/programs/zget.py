# zget.py outdir band(s, e.g. g,r) "ra dec" ... : ZTF single measurements, one file per place
import sys,urllib.request,os
tot=0
for p in sys.argv[3:]:
    r,d=p.split()
    for b in sys.argv[2].split(','):
        u=f'https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves?POS=CIRCLE%20{r}%20{d}%200.0004&BANDNAME={b}&FORMAT=CSV&BAD_CATFLAGS_MASK=32768'; f=f'{sys.argv[1]}/zl_{r}_{d}_{b}.csv'
        if os.path.exists(f): continue
        for t in range(2):
            try: x=urllib.request.urlopen(u,timeout=120).read(); open(f,'wb').write(x); tot+=len(x); break
            except Exception as e: print(p,b,e)
print('MB',tot/1e6)
