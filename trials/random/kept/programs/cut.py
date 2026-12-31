# cut.py out.png fov_arcsec hips,hips,... "ra dec" ... : grid of pictures (CDS hips2fits), one row per place
import sys,urllib.request,urllib.parse,io,time
from PIL import Image,ImageDraw
out,fov,hs=sys.argv[1],float(sys.argv[2]),sys.argv[3].split(','); P=[p.split() for p in sys.argv[4:]]; N=300
w=Image.new('RGB',(N*len(hs)+4*len(hs),(N+4)*len(P)),'red'); D=ImageDraw.Draw(w)
for i,(r,d) in enumerate(P):
    for j,h in enumerate(hs):
        u='https://alasky.cds.unistra.fr/hips-image-services/hips2fits?'+urllib.parse.urlencode(dict(hips=h,width=N,height=N,projection='TAN',coordsys='icrs',format='jpg',ra=r,dec=d,fov=fov/3600))
        for t in range(2):
            try: im=Image.open(io.BytesIO(urllib.request.urlopen(u,timeout=90).read())).convert('RGB'); break
            except Exception as e: im=Image.new('RGB',(N,N),(60,0,60)); err=e; time.sleep(2)
        w.paste(im,(j*(N+4),i*(N+4)))
    D.text((4,i*(N+4)+4),f'{r} {d}',fill='yellow')
w.save(out)
