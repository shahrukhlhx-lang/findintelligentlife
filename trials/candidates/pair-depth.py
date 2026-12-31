# depth, time and colour of the pair through the years (ZTF); wave outside the eclipses; positions
import runpy,pathlib,numpy as np
D=pathlib.Path(__file__).parent; t_=runpy.run_path(str(D/'pair-trend.py'),run_name='x'); X,ME,phase,ecl,season,mids,line,P,T0,PH1,PH2,main=[t_[k] for k in 'X ME phase ecl season mids line P T0 PH1 PH2 main'.split()]
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): O=main()
rng=np.random.default_rng(4); from scipy.optimize import minimize
B={}
for b in 'gr':
    v=X[ME[b]].copy(); d=dict(zip(O[b]['Y'],O[b]['E'])); v[:,2]-=np.array([d.get(int(s),0) for s in season(v[:,1])]); B[b]=v
def slow(b,t): # light outside, straight line through all points outside, corrected
    v=B[b]; o=~ecl(phase(v[:,0])); c=np.polyfit(v[o,1]-59500,v[o,2],1); return np.polyval(c,t-59500),c,o
if __name__=='__main__':
    print('time covered',B['r'][0,1],B['r'][-1,1])
    c={}
    for b in 'gr':
        _,c[b],o=slow(b,B[b][:,1]); v=B[b]; res=v[o,2]-np.polyval(c[b],v[o,1]-59500); print(b,'line, mmag/yr',c[b][0]*365250,'at 59500',c[b][1],'scatter left',1.4826*np.median(abs(res)),'typical error',np.median(v[o,3]))
        for f in (1,2):
            for h,(lo,hi) in (('first half ',(58000,59792)),('second half',(59792,61500))):
                pass
    print('\ncolour: green change per red change')
    g,r=np.array(O['g']['d']),np.array(O['r']['d']); 
    def ratio(i): return np.polyfit(r[i],g[i],1)[0]
    n=len(g); i=np.arange(n); j=np.array([ratio(np.delete(i,k)) for k in i]); print('ratio of slopes from seasons',ratio(i),'+-',np.sqrt((n-1)/n*((j-j.mean())**2).sum()),'without 2017:',ratio(i[1:]))
    # same-night colour
    o1,o2=~ecl(phase(B['g'][:,0])),~ecl(phase(B['r'][:,0])); G,R=B['g'][o1],B['r'][o2]; prs=[(a[1],a[2]-R[k,2],R[k,2]) for a in G for k in [np.argmin(abs(R[:,1]-a[1]))] if abs(R[k,1]-a[1])<.25]; prs=np.array(prs); m=mids(prs[:,0],prs[:,1],4); print('same-night green minus red',len(prs),{k:round(x,3) for k,x in m.items()},'slope mmag/yr',[round(1000*x,2) for x in line(m)])
    print('\ndepth, magnitudes under the straight line')
    for b in 'gr':
        v=B[b]; q=v[:,2]-slow(b,v[:,1])[0]; ph=phase(v[:,0])
        for nme,c0 in (('first',PH1),('second',PH2)):
            dp=(ph-c0+.5)%1-.5; k=abs(dp)<.012; print(b,nme,'points within 0.012:',k.sum()); 
            for a in np.flatnonzero(k)[np.argsort(v[k,1])]: print('    ',round(v[a,1],3),'phase',round(dp[a],4),'depth',round(q[a],3),'+-',round(v[a,3],3))
    # one shape for each eclipse and colour (gauss with flat-free top), depth and shift free in two halves
    print('\nshape fit: gauss, width common; depth and shift in two halves')
    def boot(fun,n=200): return None
    for b in 'gr':
        v=B[b]; q=v[:,2]-slow(b,v[:,1])[0]; ph=phase(v[:,0]); h=(v[:,1]>59792).astype(int)
        for nme,c0,w in (('first',PH1,.075),('second',PH2,.05)):
            dp=(ph-c0+.5)%1-.5; k=np.flatnonzero(abs(dp)<w+.02)
            def model(p,dp,h): return np.where(h,p[1],p[0])*np.exp(-.5*((dp-np.where(h,p[3],p[2]))/p[4])**2)
            def cost(p,k): return (np.sqrt(1+((q[k]-model(p,dp[k],h[k]))/np.hypot(v[k,3],.012))**2)-1).sum()
            f=lambda k:minimize(cost,[.4,.4,0,0,.017],args=(k,),method='Nelder-Mead',options=dict(maxiter=4000,maxfev=4000)).x
            p=f(k); s=np.array([f(rng.choice(k,len(k))) for _ in range(150)]); e=.5*(np.percentile(s,84,0)-np.percentile(s,16,0)); dd=s[:,1]-s[:,0]; ds=s[:,3]-s[:,2]; e2=[.5*(np.percentile(x,84)-np.percentile(x,16)) for x in(dd,ds)]
            print(b,nme,len(k),'in half 1/2:',(h[k]==0).sum(),(h[k]==1).sum(),'depth',p[:2].round(3),'+-',e[:2].round(3),'change',round(p[1]-p[0],3),'+-',round(e2[0],3),'| shift',p[2:4].round(4),'change',round(p[3]-p[2],4),'+-',round(e2[1],4),'width',p[4].round(4))
    print('\nwave outside the eclipses, by season: half swing of P and P/2 (red, green), and tries as strong among 300 shuffles')
    for b in 'gr':
        v=B[b]; o=~ecl(phase(v[:,0])); v=v[o]; q=v[:,2]-slow(b,v[:,1])[0]; s=season(v[:,1]); ph=phase(v[:,0])
        for y in [None]+list(np.unique(s)):
            k=(s==y) if y else s>0; k&=abs(q)<.15
            if k.sum()<15: continue
            x=2*np.pi*ph[k]; A=np.c_[np.ones(k.sum()),np.sin(x),np.cos(x),np.sin(2*x),np.cos(2*x)]; z=q[k]; F=lambda z:(lambda c:(np.hypot(c[1],c[2]),np.hypot(c[3],c[4]),((A@c-c[0])**2).sum()))(np.linalg.lstsq(A,z,rcond=None)[0]); a=F(z); n=np.mean([F(rng.permutation(z))[2]>=a[2] for _ in range(300)]); print(b,y,k.sum(),'P',round(a[0],4),'P/2',round(a[1],4),'chance',round(float(n),3),'scatter',round(1.4826*np.median(abs(z-np.median(z))),4))
    print('\nposition by season (ZTF, mas from first)')
    for b in 'gr':
        v=B[b]; v=v[~ecl(phase(v[:,0]))]; a,d=mids(v[:,1],v[:,11]),mids(v[:,1],v[:,12]); y0=min(a); print(b,{y:(round((a[y]-np.mean(list(a.values())))*3.6e6*.9626),round((d[y]-np.mean(list(d.values())))*3.6e6)) for y in a})
    i=X[ME['i']]; i=i[~ecl(phase(i[:,0]))]; print('\ni band',mids(i[:,1],i[:,2],3)); i=X[ME['r2']]; i=i[~ecl(phase(i[:,0]))]; print('red, second field 1356',mids(i[:,1],i[:,2],3))
