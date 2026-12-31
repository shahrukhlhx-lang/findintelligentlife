# g_glow.py : is the wide weak glow (seen by eye near +270,-300 arcsec) more than chance? Blobs are cut out (45"). Chance counts all places tried (1000 made-up skies, seed 21).
import numpy as np,csv,pathlib
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from scipy.ndimage import gaussian_filter
H=pathlib.Path(__file__).parent; e=np.load(H/'field.npz'); R,D=131.0582,-70.4024; rng=np.random.default_rng(21)
x=(e['RA']-R)*np.cos(np.radians(D))*3600; y=(e['DEC']-D)*3600; E=e['PI']/1000
Bl=[(float(o['x']),float(o['y'])) for o in csv.DictReader(open(H/'blobs.csv'))]+[(185,750),(325,-700),(820,-75),(750,-120)]
def free(a,b): return np.all([np.hypot(a-p,b-q)>45 for p,q in Bl],0)&(np.hypot(a,b)<800)
g=np.arange(-800,801,5.); GX,GY=np.meshgrid(g,g); F=free(GX,GY); fx,fy=GX[F],GY[F]
C=[(a,b) for a in range(-640,641,40) for b in range(-640,641,40) if np.hypot(a,b)<640]
AR={r:np.array([(np.hypot(fx-a,fy-b)<r).mean() for a,b in C]) for r in (90,150,220)}; CA=np.array(C)
def scan(px,py,r):
    n=((px[None]-CA[:,:1])**2+(py[None]-CA[:,1:])**2<r*r).sum(1); ar=AR[r]; m=ar*len(px); z=(n-m)/np.sqrt(np.maximum(m,1)); return n,m,z
for nm,l,h in (('0.6-2.3',.6,2.3),('0.2-0.6',.2,.6),('2.3-5.0 (control)',2.3,5)):
    k=(E>=l)&(E<h)&free(x,y); px,py=x[k],y[k]
    for r in (90,150,220):
        n,m,z=scan(px,py,r); i=z.argmax(); s=[]
        for _ in range(1000 if r==150 else 0):
            q=rng.integers(0,len(fx),len(px)); s.append(scan(fx[q],fy[q],r)[2].max())
        j=int(np.argmin([np.hypot(a-270,b+300) for a,b in C]))
        print(f'{nm} keV r={r}": photons {len(px)}; best place {C[i]} n={n[i]} expected {m[i]:.1f} z={z[i]:.1f}; at {C[j]} n={n[j]} exp {m[j]:.1f} z={z[j]:.1f}; made-up skies with a z as high: {sum(np.array(s)>=z[i])}/{len(s)}')
k=(E>=.6)&(E<2.3)&free(x,y); px,py=x[k],y[k]; w=np.hypot(px-270,py+300)<200; cx,cy=px[w].mean(),py[w].mean()
for _ in range(10): w=np.hypot(px-cx,py-cy)<200; cx,cy=px[w].mean(),py[w].mean()
print('middle of the glow',round(cx),round(cy),'-> RA %.4f Dec %.4f'%(R+cx/3600/np.cos(np.radians(D)),D+cy/3600))
r=np.arange(0,401,50); n=[]; 
for a,b in zip(r[:-1],r[1:]):
    d=np.hypot(px-cx,py-cy); A=((np.hypot(fx-cx,fy-cy)>=a)&(np.hypot(fx-cx,fy-cy)<b)).sum()*25/3600; c=((d>=a)&(d<b)).sum(); n.append((a,b,c,round(A,2),round(c/A,2),round(np.sqrt(c)/A,2)))
print('ring in, out, photons, sq arcmin, photons per sq arcmin, error'); [print(*q) for q in n]
fig,ax=plt.subplots(1,2,figsize=(17,8))
for a,(l,h) in zip(ax,((.6,2.3),(2.3,5))):
    k=(E>=l)&(E<h); J=gaussian_filter(np.histogram2d(y[k],x[k],[np.arange(-820,821,8)]*2)[0],4); a.imshow(J,origin='lower',extent=[-820,820]*2,cmap='inferno',vmax=np.percentile(J,99)); a.add_patch(plt.Circle((cx,cy),200,fill=False,color='c')); a.set_title(f'shot 21, eROSITA {l}-{h} keV, smoothed 32 arcsec'); a.set_xlabel('offset RA*cos(dec), arcsec'); a.set_ylabel('offset dec, arcsec')
plt.tight_layout(); plt.savefig(H/'pic_glow.png',dpi=60)
