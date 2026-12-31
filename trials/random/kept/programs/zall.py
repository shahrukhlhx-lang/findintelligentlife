# zall.py out.png file... : ZTF curves, g green r red, seasonal medians in black
import sys,csv,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, os
fs=sys.argv[2:]; K={}
for f in fs: K.setdefault(os.path.basename(f).rsplit('_',1)[0],[]).append(f)
n=len(K); nc=3; fig,a=plt.subplots((n+nc-1)//nc,nc,figsize=(21,3.4*((n+nc-1)//nc)),squeeze=False)
for (k,L),ax in zip(K.items(),a.flat):
    for f in L:
        r=[x for x in csv.DictReader(open(f)) if x.get('catflags')=='0']; g={}
        for x in r: g.setdefault(x['oid'],[]).append((float(x['mjd']),float(x['mag'])))
        for o,v in g.items():
            v=np.array(v)
            if len(v)<30: continue
            c={'g':'g','r':'r'}[f[-5]]; ax.plot(v[:,0],v[:,1],'.',c=c,ms=2,alpha=.4)
            s=np.floor(v[:,0]/60); u=[q for q in np.unique(s) if (s==q).sum()>4]; ax.plot([np.median(v[s==q,0]) for q in u],[np.median(v[s==q,1]) for q in u],'k-',lw=1)
    lo,hi=ax.get_ylim(); ax.set_ylim(hi,lo); ax.set_title(k[3:],fontsize=9)
plt.tight_layout(); plt.savefig(sys.argv[1],dpi=50)
