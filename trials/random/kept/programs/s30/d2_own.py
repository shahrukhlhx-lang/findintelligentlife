# d2_own.py : replaces d_own.py (no FITS): colours from the single measurements (median), pictures with axes
import csv,io,os,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from PIL import Image
RA,DE=91.7855,-15.1970; P=list(csv.DictReader(open('picks.csv'))); W=csv.writer(open('single.csv','w')); W.writerow('n kind band catalogue median_of_singles error n first_mjd last_mjd faintest brightest'.split())
pages=[plt.subplots(5,6,figsize=(15,13.5)) for _ in range(2)]
for p in P[:30]:
    n=int(p['n']); f=f'raw/det{n}.csv'; o={}; t=''
    if os.path.exists(f):
        D=list(csv.DictReader(open(f)))
        for j,b in enumerate('grizy',1):
            v=[(float(r['obsTime']),-2.5*np.log10(float(r['psfFlux'])/3631),float(r['psfFluxErr'])/float(r['psfFlux'])) for r in D if r['filterID']==str(j) and float(r['psfFlux'])>0 and float(r['psfQfPerfect'])>.85]
            if not v: continue
            m=np.array([x[1] for x in v]); e=max(1.25*(1.48*np.median(abs(m-np.median(m))) if len(m)>2 else .05)/len(m)**.5,.01); o[b]=(np.median(m),e,len(m)); W.writerow([n,p['kind'],b,p[b],round(o[b][0],3),round(e,3),len(m),round(min(x[0] for x in v),2),round(max(x[0] for x in v),2),round(m.max(),2),round(m.min(),2)])
        c='grizy'; print(n,p['kind'],'singles:',' '.join(f'{u}-{w} {o[u][0]-o[w][0]:.2f}+-{np.hypot(o[u][1],o[w][1]):.2f}' for u,w in zip(c,c[1:]) if u in o and w in o),'| catalogue',' '.join('%.2f'%(float(p[u])-float(p[w])) for u,w in zip(c,c[1:])),'| numbers','/'.join(str(o[u][2]) if u in o else '0' for u in c))
    else: print(n,p['kind'],'singles NOT CHECKED')
    for h,s in enumerate(('','zrg')):
        q=(n-1)%15; a=pages[(n-1)//15][1][q//3][(q%3)*2+h]
        try: a.imshow(Image.open(f'raw/p{n}{s}.jpg'),extent=[15,-15,-15,15])
        except Exception: pass
        a.set_title(f"{n} {p['kind']} {'z,r,g' if s else 'y,i,g'} r={p['r']} g-i={p['g-i']}",fontsize=7); a.tick_params(labelsize=5)
for j,(fig,_) in enumerate(pages,1): fig.suptitle(f'Shot 30: the 30 extremes, page {j}, Pan-STARRS stack colours, 30 arcsec wide, offsets in arcsec, east left'); fig.tight_layout(); fig.savefig(f'extremes{j}.png',dpi=68); plt.close(fig)
fig,A=plt.subplots(5,6,figsize=(15,13.5))
for a,p in zip(A.ravel(),P[30:]):
    try: a.imshow(Image.open(f"raw/p{p['n']}.jpg"),extent=[15,-15,-15,15])
    except Exception: pass
    a.set_title(f"{p['n']} random r={p['r']} g-i={p['g-i']}",fontsize=7); a.tick_params(labelsize=5)
fig.suptitle('Shot 30: 30 random objects (seed 30), y,i,g, offsets in arcsec'); fig.tight_layout(); fig.savefig('randoms.png',dpi=65); plt.close()
for k in range(9):
    a0=np.asarray(Image.open(f'raw/piece{k+1}.jpg').convert('RGB')).copy()
    if os.path.exists(f'raw/piece{k+1}b.jpg'): b0=np.asarray(Image.open(f'raw/piece{k+1}b.jpg').convert('RGB')); w=(a0.min(2)>250)&(np.arange(960)[:,None]<400); a0[w]=b0[w]
    e0,n0=-(k%3-1)*480.2,(1-k//3)*480.2; fig,a=plt.subplots(figsize=(13,13.3)); a.imshow(a0,extent=[e0+240,e0-240,n0-240,n0+240]); t=np.linspace(0,7,300); a.plot(720*np.cos(t),720*np.sin(t),'c',lw=.6); a.set_xlim(e0+240,e0-240); a.set_ylim(n0-240,n0+240); a.set_title(f'Shot 30 piece {k+1}: Pan-STARRS stack y,i,g, offsets from {RA} {DE}'); a.set_xlabel('east (arcsec)'); a.set_ylabel('north (arcsec)'); fig.tight_layout(); fig.savefig(f'field{k+1}.png',dpi=65); plt.close()
