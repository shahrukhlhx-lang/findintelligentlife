# n_rest.py : is something left of the glow when the three listed points (30" and 45") are cut out? And do galaxies crowd there (NSC DR2, NOIRLab)?
import numpy as np,pathlib,csv,io; from fetch import get
H=pathlib.Path(__file__).parent; e=np.load(H/'field.npz'); R,D=131.2662,-70.4793; f=np.cos(np.radians(D))*3600
x=(e['RA']-R)*f; y=(e['DEC']-D)*3600; E=e['PI']/1000; k=(E>.6)&(E<2.3); x,y=x[k],y[k]
B=[((float(o['ra'])-R)*f,(float(o['dec'])-D)*3600) for o in csv.DictReader(open(H/'blobs.csv'))]; P=[((a-R)*f,(d-D)*3600) for a,d in ((131.286018,-70.497324),(131.187197,-70.470041),(131.356416,-70.492317),(131.328484,-70.596745))]
g=np.arange(-420,421,3.); GX,GY=np.meshgrid(g,g); inn=lambda a,b:np.hypot(a+(R-131.0582)*f*0+(R-131.0582)*f,b+(D+70.4024)*3600)<800
for cut in (0,30,45):
    F=lambda a,b:np.all([np.hypot(a-p,b-q)>45 for p,q in B],0)&np.all([np.hypot(a-p,b-q)>cut for p,q in P],0)&inn(a,b)
    d=np.hypot(x,y)[F(x,y)]; G=np.hypot(GX,GY)[F(GX,GY)]; n=(d<200).sum(); m=((d>240)&(d<400)).sum(); a=(G<200).sum()/((G>240)&(G<400)).sum(); print(f'points cut out {cut}": {n} photons, expected {m*a:.1f}, excess {n-m*a:.0f} +- {np.sqrt(n+m*a*a):.0f} ({(n-m*a)/np.sqrt(n+m*a*a):.1f} sigma)')
q=f"SELECT ra,dec,gmag,rmag,imag,zmag,class_star,ndet FROM nsc_dr2.object WHERE q3c_radial_query(ra,dec,{R},{D},0.25)"
b=get('https://datalab.noirlab.edu/tap/sync','raw/nsc.csv','NSC DR2',dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',QUERY=q),timeout=100)
if b:
    r=list(csv.DictReader(io.StringIO(b.decode()))); print('NSC rows',len(r))
    if len(r)>10:
        v=lambda c:np.array([float(z[c] or 99) for z in r]); s=np.hypot((v('ra')-R)*f,(v('dec')+-D)*3600)
        for c in ('gmag','rmag','imag','zmag'): print(c,(v(c)<90).sum())
        for c,l in (('rmag',21),('rmag',22.5),('zmag',20),('zmag',21.5)):
            w=(v('class_star')<.3)&(v(c)<l); print(f'galaxy-like {c}<{l}: inside 200" {(w&(s<200)).sum()}, expected from 300-900" {(w&(s>300)&(s<900)).sum()*200**2/(900**2-300**2):.1f}')
