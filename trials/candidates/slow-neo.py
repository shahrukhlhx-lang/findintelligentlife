# NEOWISE (kept files of looks 2 and 6): visits of ours minus the middle of like-bright neighbours, W1 and W2; every neighbour against the others
import runpy,pathlib,csv,json,numpy as np
from scipy.spatial import cKDTree
D=pathlib.Path(__file__).resolve().parent; N=runpy.run_path(str(D/'slow-net.py')); H,S=N['H'],N['S']; out={}
for s,v in S.items():
    r0=[r for r in csv.DictReader(open(v['neo'])) if r['w1sigmpro'] and r['w2sigmpro'] and r['w2mpro'] and int(r['qual_frame'])>0 and r['cc_flags'][:2]=='00' and float(r.get('qi_fact') or 1)>0 and (r.get('moon_masked') or '00')[:1]=='0' and float(r.get('saa_sep') or 9)>0]
    a=np.array([[float(r[k]) for k in('ra','dec','mjd','w1mpro','w1sigmpro','w2mpro','w2sigmpro')] for r in r0]); cd=np.cos(np.radians(v['de'])); P=np.c_[(a[:,0]-v['ra'])*cd,a[:,1]-v['de']]*3600; T=cKDTree(P)
    me=T.query_ball_point([0,0],3); m1=np.median(a[me,3]); 
    k=np.flatnonzero(abs(a[:,3]-m1)<(1.0 if s=='A' else 1.6)); used=np.zeros(len(a),bool); used[T.query_ball_point([0,0],10)]=True; L=[]
    for i in k:
        if used[i]: continue
        q=T.query_ball_point(P[i],3); used[q]=True; c=np.median(P[q],0); q=T.query_ball_point(c,3); used[q]=True
        if len(q)>.7*len(me): L.append(q)
    t0=np.sort(a[me,2]); cut=t0[np.r_[True,np.diff(t0)>60]]-1; vis=lambda t:np.searchsorted(cut,t,side='right')-1
    print('\n##',s,'points',len(me),'middle W1',round(m1,3),'neighbours',len(L),'visits',len(cut))
    for b,j in(('W1',3),('W2',5)):
        f=lambda q:np.array([np.median(a[q,j][vis(a[q,2])==u]) if (vis(a[q,2])==u).sum()>=4 else np.nan for u in range(len(cut))]); y=f(np.array(me)); Q=np.array([f(np.array(q)) for q in L]); Q=Q[np.isfinite(Q[:,np.isfinite(y)]).all(1)]; Q=Q-np.nanmean(Q,1)[:,None]; good=np.isfinite(y)
        E=np.nanmedian(Q,0); d=y-E; W=np.array([q-np.nanmedian(np.delete(Q,i,0),0) for i,q in enumerate(Q)]); sc=1.4826*np.median(abs(W[:,good]-np.median(W[:,good],1)[:,None]),0); t=np.array([np.median(a[me,2][vis(a[me,2])==u]) for u in range(len(cut))])
        e=np.array([1.2533*np.std(a[me,j][vis(a[me,2])==u])/max(1,(vis(a[me,2])==u).sum())**.5 for u in range(len(cut))]); print(b,'comparison',len(Q),[(round(2018+(x-58119)/365.25,2),round(z,3),round(w,3)) for x,z,w in zip(t,d-np.nanmean(d),e)]); print('   spread of neighbours per visit',np.median(sc).round(4),'range ours',np.nanmax(d)-np.nanmin(d),'theirs as large',int((np.nanmax(W[:,good],1)-np.nanmin(W[:,good],1)>=np.nanmax(d)-np.nanmin(d)).sum()),'of',len(W))
        for nm,g in(('all',good),('since 2018.3',good&(t>58239))):
            x=t[g]/365.25; sl=np.polyfit(x,d[g],1)[0]; r=d[g]-np.polyval(np.polyfit(x,d[g],1),x); es=np.sqrt((r**2).sum()/(g.sum()-2)/((x-x.mean())**2).sum()); ws=np.array([np.polyfit(x,q[g],1)[0] for q in W]); print('   slope',nm,(sl*1000).round(2),'+-',(es*1000).round(2),'mmag/yr; theirs spread',(1480*np.median(abs(ws))).round(2),'as steep',int((abs(ws)>=abs(sl)).sum()))
        out[s+b]=dict(t=t.tolist(),d=d.tolist(),e=np.hypot(e,np.median(sc)).tolist())
json.dump(out,open(H/'neo.json','w'))
