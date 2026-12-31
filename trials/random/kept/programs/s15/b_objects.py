# b_objects.py : shot 15, plan: detections within 3 arcsec are one object; middle colour, colour per visit. Writes objects.csv, picked.csv, colour.png
import csv,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from scipy.spatial import cKDTree
R0,D0=41.2172,1.7447; T=list(csv.DictReader(open('neo.csv'))); g=lambda c:np.array([float(r[c]) if r[c] not in('','null') else np.nan for r in T]); ra,de,t,w1,e1,w2,e2,qf=map(g,'ra dec mjd w1mpro w1sigmpro w2mpro w2sigmpro qual_frame'.split()); cc=np.array([r['cc_flags'] for r in T])
bad=(qf==0)|np.array([c[0]!='0' or c[1]!='0' for c in cc]); print('rows',len(T),'not used for numbers',bad.sum(),'dates',t.min(),t.max())
x=(ra-R0)*np.cos(np.radians(D0))*3600; y=(de-D0)*3600; X=np.c_[x,y]; K=cKDTree(X); n=K.query_ball_point(X,3,return_length=True); lab=-np.ones(len(x),int); k=0
for i in np.argsort(-n,kind='stable'):
    if lab[i]>=0 or n[i]<12: continue
    q=np.array([j for j in K.query_ball_point(X[i],3) if lab[j]<0]); 
    if len(q)<12: continue
    c=np.median(X[q],0); q=np.array([j for j in K.query_ball_point(c,3) if lab[j]<0]); lab[q]=k; k+=1
print('objects with 12 or more detections',k,'detections that belong to none',(lab<0).sum()); np.savez('lab.npz',lab=lab)
mad=lambda v:1.4826*np.median(abs(v-np.median(v))); O=[]
for j in range(k):
    a=(lab==j); m=a&~bad&np.isfinite(w1)&np.isfinite(w2)&np.isfinite(e1)&np.isfinite(e2)
    if m.sum()<12: continue
    c=w1[m]-w2[m]; tt=t[m]; v=np.r_[0,np.cumsum(np.diff(np.sort(tt))>10)]; o=np.argsort(tt); c_=c[o]; V=[(np.median(tt[o][v==u]),np.median(c_[v==u]),max(1.2533*mad(c_[v==u])/np.sqrt((v==u).sum()),.01),(v==u).sum()) for u in np.unique(v) if (v==u).sum()>=5]; V=np.array(V).reshape(-1,4)
    if len(V)>3: w=1/V[:,2]**2; mu=(w*V[:,1]).sum()/w.sum(); chi=(w*(V[:,1]-mu)**2).sum()/(len(V)-1); rg=np.ptp(V[:,1])
    else: chi=rg=np.nan
    O.append((j,np.median(ra[a]),np.median(de[a]),m.sum(),a.sum(),np.median(w1[m]),np.median(w2[m]),np.median(c),1.2533*mad(c)/np.sqrt(m.sum()),len(V),chi,rg))
O=np.array(O); b=np.round(O[:,5]/.5); z=np.full(len(O),np.nan)
for u in np.unique(b):
    s=b==u
    if s.sum()>=5: z[s]=(O[s,7]-np.median(O[s,7]))/max(mad(O[s,7]),.02)
print('objects with W1 and W2 numbers',len(O)); H='id,ra,dec,n_used,n_all,W1,W2,colour,colour_err,visits,chi2_visit,range_visit,z'; np.savetxt('objects.csv',np.c_[O,z],delimiter=',',header=H,comments='',fmt='%.5f')
I=np.argsort(O[:,7]); P=[('reddest',i) for i in I[::-1][:10]]+[('bluest',i) for i in I[:10]]; J=np.where(np.isfinite(O[:,10]),O[:,10],-1); P+=[('change',i) for i in np.argsort(-J)[:10]]; P+=[('chance',i) for i in np.random.default_rng(15).choice(len(O),30,replace=False)]
w=csv.writer(open('picked.csv','w')); w.writerow(['why']+H.split(','))
for q,i in P: w.writerow([q,int(O[i,0])]+['%.5f'%O[i,1],'%.5f'%O[i,2]]+['%.3f'%u for u in O[i,3:]]+['%.1f'%z[i]])
print(open('picked.csv').read())
f,a=plt.subplots(1,2,figsize=(15,6)); a[0].errorbar(O[:,5],O[:,7],O[:,8],fmt='k.',lw=.5); a[0].set(xlabel='W1 (mag, Vega)',ylabel='W1 minus W2 (mag)',title='Shot 15: NEOWISE colour of every object'); a[1].semilogy(O[:,5],O[:,10],'k.'); a[1].set(xlabel='W1 (mag, Vega)',ylabel='chi-square per visit of the colour',title='change of colour over the years'); plt.tight_layout(); plt.savefig('colour.png',dpi=70)
