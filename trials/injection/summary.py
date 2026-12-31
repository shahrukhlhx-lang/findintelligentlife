"""summary.py : from look-NN-places.csv to look-NN.csv (numbers of the figure) and look-NN.png, for every look that is there. Start: data/random/env/bin/python trials/injection/summary.py"""
import csv,glob,pathlib,re,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
H=pathlib.Path(__file__).resolve().parent
def wil(k,n,z=1.959964): p=k/n; d=1+z*z/n; c=(p+z*z/2/n)/d; h=z*np.sqrt(p*(1-p)/n+z*z/4/n/n)/d; return p,max(0,c-h),min(1,c+h)
def cross(X,P,a):
    for i in range(1,len(X)):
        if P[i-1]<a<=P[i]: return f'{np.exp(np.interp(a,[P[i-1],P[i]],np.log([X[i-1],X[i]]))):.3g}'
    return 'at or below the weakest' if P[0]>=a else 'never reached'
F={}
for f in sorted(glob.glob(str(H/'look-*-places*.csv'))): F.setdefault(re.search(r'look-(\d+)',f)[1],[]).extend(csv.DictReader(open(f)))
for n,R in F.items():
    out=[]; sig=list(dict.fromkeys(r['signal'] for r in R)); fig,ax=plt.subplots(1,len(sig),figsize=(6.2*len(sig),4.4),squeeze=False)
    for g,a in zip(sig,ax[0]):
        X=list(dict.fromkeys(float(r['strength']) for r in R if r['signal']==g)); C={'all places':('hit',0),'only places that pass the rules for good data':('hit',1),'among the first three, all places':('strict_hit',0),'opened, limit not asked':('opened',0)}; u=R[0]['unit']
        for (name,(k,good)),st in zip(C.items(),('ko-','bs--','r^-','g:')):
            P=[]
            for x in X:
                q=[r for r in R if r['signal']==g and float(r['strength'])==x and (not good or r['good_data']=='1')]; h=sum(int(r[k]) for r in q); w=wil(h,len(q)); P.append(w); out.append([n,g,x,u,name,h,len(q)]+['%.3f'%v for v in w])
            P=np.array(P); a.errorbar(X,P[:,0]*100,[np.maximum(0,P[:,0]-P[:,1])*100,np.maximum(0,P[:,2]-P[:,0])*100],fmt=st,ms=4,lw=1,capsize=2,label=name); print('look',n,g,'|',name,'| half',cross(X,P[:,0],.5),'| 90%',cross(X,P[:,0],.9),'|',' '.join(f'{x:g}:{100*p:.0f}' for x,p in zip(X,P[:,0])))
        a.set_xscale('log'); a.set_xticks(X,[f'{x:g}' for x in X]); a.minorticks_off(); a.set_ylim(-3,103); a.axhline(50,c='.8',lw=.6); a.axhline(90,c='.8',lw=.6); a.set_xlabel(f'strength of the made-up signal ({u})'); a.set_ylabel('found (%)'); a.set_title(f'Look {n}: {g.replace("_"," ")}')
    ax[0][0].legend(fontsize=7); fig.tight_layout(); fig.savefig(H/f'look-{n}.png',dpi=80); plt.close()
    w=csv.writer(open(H/f'look-{n}.csv','w')); w.writerow('look,signal,strength,unit,counted,found,places,share,low95,high95'.split(',')); w.writerows(out)
