# a7_lc.py : ready ZTF light curves (r, good points only) of the picked and random stars; seasonal medians; sheet a7_lc.png
import json,csv,io,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from net import *
P=json.load(open('pick.json')); L={}
for w in('motion','diff','bright','random'):
    for q in P[w][:10 if w!='random' else 30]: L.setdefault(int(q['i']),(w,q))
nc=7; n=-(-len(L)//nc); f,a=plt.subplots(n,nc,figsize=(27,2.6*n),squeeze=False)
for (i,(w,q)),ax in zip(L.items(),a.flat):
    r,d=float(q['ra']),float(q['dec']); b=get(f'https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves?POS=CIRCLE%20{r:.5f}%20{d:.5f}%200.0004&BANDNAME=r&FORMAT=CSV&BAD_CATFLAGS_MASK=32768',None,f'raw/lc/{i}.csv','ZTF light curves, newest public release','ready light curve',tries=2,timeout=60); ax.set_title(f'{w} {r:.4f} {d:.4f} r {q["r"]:.1f}',fontsize=7)
    R=[x for x in csv.DictReader(io.StringIO((b or b'').decode()))]; R=[x for x in R if x['catflags']=='0']; 
    if len(R)<30: ax.text(.2,.5,f'{len(R)} points'); print(i,w,'%.5f %.5f'%(r,d),'points',len(R)); continue
    o={}; [o.setdefault(x['oid'],[]).append((float(x['mjd']),float(x['mag']),float(x['magerr']))) for x in R]; T=[];M=[];S=[]
    for v in o.values(): v=np.array(v); T+=list(v[:,0]); M+=list(v[:,1]-np.median(v[:,1])); S+=list(v[:,2])
    T,M,S=map(np.array,(T,M,S)); ax.plot(T,M,'k.',ms=1.5); s=np.floor((T-58200)/365.25); y=[np.median(M[s==k]) for k in np.unique(s)]; e=[1.25*np.std(M[s==k])/np.sqrt((s==k).sum()) for k in np.unique(s)]; ax.errorbar([np.median(T[s==k]) for k in np.unique(s)],y,e,fmt='r-o',ms=3); u=max(.08,np.percentile(abs(M),98)*1.3); ax.set_ylim(u,-u); ax.set_xlabel('MJD',fontsize=6); ax.set_ylabel('r minus middle (mag)',fontsize=6); ax.tick_params(labelsize=6)
    print(i,w,'%.5f %.5f'%(r,d),'points',len(T),'scatter %.3f'%(1.4826*np.median(abs(M))),'given error %.3f'%np.median(S),'yearly medians',' '.join('%+.3f'%z for z in y))
plt.tight_layout(); plt.savefig('a7_lc.png',dpi=50); print('MB',total())
