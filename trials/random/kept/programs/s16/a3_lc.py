# a3_lc.py : light curves (Gaia DR4 G, means per visit) of extreme, fast, pair and random stars; all stars ranked by scatter; writes lists for pics.py
import json,csv,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
R=list(csv.DictReader(open('raw/gaia_dr4.csv'))); P=json.load(open('pick.json')); z=np.load('raw/lc.npz'); o=np.argsort(z['sid'],kind='stable'); s=z['sid'][o]; L={int(q[0]):i for q,i in ((z['sid'][i],i) for i in np.split(o,np.flatnonzero(np.diff(s))+1))}
def cur(i):
    k=L.get(int(R[i]['source_id'])); 
    if k is None: return None
    t,f,e=z['t'][k],z['f'][k],z['e'][k]; g=np.isfinite(t*f*e)&(f>0); t,f,e=t[g],f[g],e[g]; j=np.argsort(t); return t[j],f[j],e[j]
def gal(I,out,nc=6):
    n=-(-len(I)//nc); fig,a=plt.subplots(n,nc,figsize=(26,2.9*n),squeeze=False)
    for i,ax in zip(I,a.flat):
        c=cur(i); r=R[i]; ax.set_title(f"{r['source_id']} G {float(r['phot_g_mean_mag']):.1f}",fontsize=8)
        if c is None: ax.text(.3,.5,'not downloaded'); continue
        t,f,e=c
        if len(t)<3: ax.text(.3,.5,f'{len(t)} measurements'); continue
        m=np.median(f); ax.errorbar(t,f/m,e/m,fmt='k.',ms=3,lw=.4); lo,hi=np.percentile(f/m,[2,98]); q=max(.02,hi-lo)*.6; ax.set_ylim(lo-q,hi+q); ax.set_xlabel('Gaia time (days)',fontsize=6); ax.set_ylabel('flux / median',fontsize=6); ax.tick_params(labelsize=6)
    plt.tight_layout(); plt.savefig(out,dpi=48)
E1=list(dict.fromkeys(P['top']+P['fast'][:12])); prs=[i for q in P['pairs'] for i in q]
gal(E1,'a3_extreme.png'); gal(P['rand'],'a3_random.png'); gal(list(dict.fromkeys(prs)),'a3_pairs.png')
for n,I in (('extreme',P['top']+[P['fast'][0]]),('pairs',prs),('random',P['rand'])):
    csv.writer(open(f'list_{n}.csv','w')).writerows([[R[i][k] for k in('source_id','ra','dec','pmra','pmdec')] for i in dict.fromkeys(I)])
A=[]
for i,r in enumerate(R):
    c=cur(i)
    if c is None or len(c[0])<15 or not r['ruwe'] or float(r['ruwe'])>1.4: continue
    t,f,e=c; m=np.median(f); x=f/m-1; A.append((i,float(r['phot_g_mean_mag']),1.4826*np.median(abs(x)),np.median(e/m),len(t),np.sum(abs(x)*m>5*np.hypot(e,.005*m))))
A=np.array(A); ex=np.array([np.median(A[abs(A[:,1]-g)<.4,2]) for g in A[:,1]]); q=A[:,2]/ex; print('light curves judged',len(A))
for k in np.argsort(-q)[:10]: r=R[int(A[k,0])]; print(r['source_id'],r['ra'][:9],r['dec'][:9],'G %.2f scatter %.4f x%.1f err %.4f n %d far %d'%(A[k,1],A[k,2],q[k],A[k,3],A[k,4],A[k,5]),r['phot_variable_flag'],r['phot_variable_best_class'],'pm',r['pmra'][:6],r['pmdec'][:6])
gal([int(A[k,0]) for k in np.argsort(-q)[:18]],'a3_scatter.png')
