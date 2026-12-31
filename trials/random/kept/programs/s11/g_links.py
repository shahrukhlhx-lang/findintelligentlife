# g_links.py <shot> "<label>:<ra>:<dec>" ... : opens once the public Pan-STARRS page of each odd thing (link for readers)
import sys; from lib import *
for p in sys.argv[2:]:
    k,r,d=p.split(':'); f=get(sys.argv[1],'https://ps1images.stsci.edu/cgi-bin/ps1cutouts',f'link_{k}.html',dict(pos=f'{r} {d}',filter='color',filetypes='stack',size=240),release='Pan-STARRS DR1/DR2 pictures',timeout=60,tries=1); print(k,f'https://ps1images.stsci.edu/cgi-bin/ps1cutouts?pos={r}+{float(d):+f}&filter=color&filetypes=stack&size=240'.replace('++','+%2B').replace('+-','+-'),f and f.stat().st_size)
