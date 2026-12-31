# sheet.py <shot> <ra> <dec> <picked.csv> <why> <out.png> [fov arcsec] : for each picked star the Pan-STARRS picture and the Gaia DR4 light curve side by side
import sys,csv; from hips import *; from pages import lcs; import numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
n,R,D,pk,why,out=sys.argv[1:7]; R,D=float(R),float(D); fov=float(sys.argv[7]) if len(sys.argv)>7 else 30
P=[r for r in csv.DictReader(open(pk)) if r['why']==why]; big=Image.open(W/f's{n}/field_ps1.jpg').convert('RGB'); L=lcs(n); C=5; K=-(-len(P)//C); h=fov/2/.5
fig,ax=plt.subplots(K,2*C,figsize=(26,2.9*K),gridspec_kw=dict(width_ratios=[1,1.7]*C),squeeze=False)
for a in ax.flat: a.axis('off')
for k,r in enumerate(P):
    a,b=ax[k//C,2*(k%C)],ax[k//C,2*(k%C)+1]; a.axis('on'); b.axis('on'); x,y=xy(R,D,float(r['ra']),float(r['dec']))
    a.imshow(np.asarray(big.crop((int(x-h),int(y-h),int(x+h),int(y+h)))),extent=(fov/2,-fov/2,-fov/2,fov/2),interpolation='nearest'); a.plot([1.5,4],[0,0],'y-',lw=.8); a.plot([0,0],[1.5,4],'y-',lw=.8); a.tick_params(labelsize=6); a.set_title(f"{k+1}  {r['ra']} {r['dec']}",fontsize=7)
    v=L.get(r['source_id'])
    if v is None: b.set_title('no curve',fontsize=7); continue
    t,f,er=v; g=er<f; m=25.6874-2.5*np.log10(f); e=1.0857*er/f; b.errorbar(t[g],m[g],e[g],fmt='k.',ms=3,lw=.5); b.invert_yaxis(); b.tick_params(labelsize=6); b.set_title(f"..{r['source_id'][-7:]} G {r['G']} n {g.sum()}",fontsize=7)
fig.suptitle(f'Shot {n}, {why}: Pan-STARRS DR1 i,r,g picture (arcsec, north up, east left) and Gaia DR4 G (mag) against time (days since 2010.0)',fontsize=11); plt.tight_layout(rect=(0,0,1,.985)); plt.savefig(out,dpi=62)
