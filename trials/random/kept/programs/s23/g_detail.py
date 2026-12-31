# g_detail.py : single Gaia measurements of chosen stars, Pan-STARRS pictures (MAST) of the picks of kinds a, b, c
import csv,pathlib,io,re,numpy as np; from fetch import get; from PIL import Image
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
H=pathlib.Path(__file__).parent; L=dict(np.load(H/'lc.npz')); P=list(csv.DictReader(open(H/'pick.csv')))
def lc(i):
    k=L['sid']==i; t,y,e=[L[q][k].astype(float) for q in 'tfe']; g=np.isfinite(t+y+e); t,y,e=t[g],y[g],e[g]; j=np.argsort(t); return t[j],y[j]/np.median(y),e[j]/np.median(y)
for i in (4198645099569044096,4198644378014501888,4198641732320470016,4198643411625100288,4198644962130088448):
    t,y,e=lc(i); k=abs(y-1)>.09; print(i,'n',len(t),'points off by more than 9%:',[(round(a,2),round(b,3),round(c,3)) for a,b,c in zip(t[k],y[k],e[k])]); w=(t>3240)&(t<3262); print('   days 3240-3262:',[(round(a,2),round(b,3)) for a,b in zip(t[w],y[w])])
Q=[p for p in P if p['kind'][0] in 'abc']; fig,ax=plt.subplots(3,6,figsize=(24,12.5))
for a,p in zip(ax.ravel(),Q):
    n=f"{p['ra']}_{p['dec']}"; b=get('https://ps1images.stsci.edu/cgi-bin/ps1filenames.py',f'raw/ps/{n}.txt','Pan-STARRS DR2 stack',dict(ra=p['ra'],dec=p['dec'],filters='gri'))
    if not b: continue
    l=[x.split() for x in b.decode().split('\n')[1:] if x]; f={x[4]:x[7] for x in l}
    if len(f)<3: a.set_title(n+' no picture'); continue
    j=get('https://ps1images.stsci.edu/cgi-bin/fitscut.cgi',f'raw/ps/{n}.jpg','Pan-STARRS DR2 stack',dict(ra=p['ra'],dec=p['dec'],size=120,output_size=360,format='jpg',red=f['i'],green=f['r'],blue=f['g'],autoscale=99.5))
    if j: a.imshow(Image.open(io.BytesIO(j)),extent=[15,-15,-15,15]); a.plot(0,0,'c+',ms=20,mew=.7)
    a.set_title(f"{p['kind']} {p['ra']} {p['dec']} G {p['G']}"); a.set_xlabel('arcsec, east left')
plt.suptitle('shot 23, Pan-STARRS i,r,g'); plt.tight_layout(); plt.savefig(H/'pic_pick_ps.png',dpi=45)
