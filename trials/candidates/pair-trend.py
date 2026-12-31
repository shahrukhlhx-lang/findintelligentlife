# main test of the plan: season middles outside the eclipses, ours minus the middle of the comparison stars
import runpy,pathlib,csv,io,collections,json,sys,numpy as np
D=pathlib.Path(__file__).parent; N=runpy.run_path(str(D/'pair-net.py')); H,P,T0,PH1,PH2=[N[k] for k in('H','P','T0','PH1','PH2')]
C=list(csv.DictReader(open(D/'pair-comparison.csv'))); ME={'g':'314112200003297','r':'314212200006514','i':'314312200006160','r2':'1356201100003570'}
K=('hjd','mjd','mag','magerr','chi','sharp','magzp','magzprms','clrcoeff','airmass','limitmag','ra','dec')
X=collections.defaultdict(list)
for f in sorted((H/'raw/zc').glob('*.csv')):
    for r in csv.DictReader(open(f)):
        if int(r['catflags'])==0: X[r['oid']].append([float(r[k]) for k in K])
X={o:np.array(sorted(v)) for o,v in X.items()}
def phase(hjd): return ((hjd-2400000.5-T0)/P)%1
def ecl(ph,a=.075,b=.050): d=lambda c:abs((ph-c+.5)%1-.5); return (d(PH1)<a)|(d(PH2)<b)
def season(mjd): return np.floor((mjd-58331)/365.25).astype(int)+2018   # begins about 1 August; 2017 = up to July 2018
def mids(t,y,n=5): s=season(t); return {int(u):float(np.median(y[s==u])) for u in np.unique(s) if (s==u).sum()>=n}
def line(d): # slope per year with uncertainty: scatter of the seasons, and leaving one out
    x=np.array(sorted(d),float); y=np.array([d[int(u)] for u in x]); n=len(x)
    if n<4: return np.nan,np.nan
    c=np.polyfit(x-x.mean(),y,1); r=y-np.polyval(c,x-x.mean()); a=np.sqrt((r**2).sum()/(n-2)/((x-x.mean())**2).sum())
    j=np.array([np.polyfit(np.delete(x,i),np.delete(y,i),1)[0] for i in range(n)]); return c[0],max(a,np.sqrt((n-1)/n*((j-j.mean())**2).sum()))
def main():
    out={}
    for b in 'gr':
        v=X[ME[b]]; o=~ecl(phase(v[:,0])); me=mids(v[o,1],v[o,2]); s=season(v[o,1]); print('\n##',b,'points',len(v),'outside',o.sum(),{u:int((s==u).sum()) for u in np.unique(s)})
        S={c['oid_'+b]:mids(X[c['oid_'+b]][:,1],X[c['oid_'+b]][:,2]) for c in C if c['oid_'+b] in X}; S={k:m for k,m in S.items() if set(me)<=set(m)}; Y=sorted(me)
        M=np.array([[m[y] for y in Y] for m in S.values()]); M=M-M.mean(1)[:,None]; E=np.median(M,0); E1=1.4826*np.median(abs(M-E),0)
        d={y:me[y]-E[i] for i,y in enumerate(Y)}; mm=np.mean(list(d.values())); sl,es=line(d); raw=line(me); L=np.array([line(dict(zip(Y,m-E))) for m in M])
        print('comparison stars',len(M)); print('season      ',Y); print('ours        ',[round(me[y],3) for y in Y]); print('theirs (mid)',[round(x,4) for x in E]); print('spread      ',[round(x,4) for x in E1]); print('ours-theirs ',[round(d[y]-mm,3) for y in Y])
        w=Y[-1]-Y[0]; print(f'slope raw {raw[0]*1000:.1f}+-{raw[1]*1000:.1f}, corrected {sl*1000:.1f}+-{es*1000:.1f} mmag/yr = {sl/es:.1f} times; over {w} yr {sl*w:.3f}+-{es*w:.3f}'); a=np.sort(abs(L[:,0]))[::-1]*w
        print('comparison: change over the same years, five largest',a[:5].round(3),'middle',np.median(a).round(4),'robust sigma of slopes*yr',round(1.4826*np.median(abs(L[:,0]-np.median(L[:,0])))*w,4),'as large as ours',int((abs(L[:,0])>=abs(sl)).sum()),'range>=ours',int((np.ptp(M-E,axis=1)>=np.ptp(list(d.values()))).sum()),'range>=.1:',int((np.ptp(M-E,axis=1)>=.1).sum()))
        for nme,j in (('zero point',6),('colour term',8),('airmass',9),('chi',4),('sharp',5),('limit',10)):
            q=mids(v[o,1],v[o,j]); z=np.median([[mids(X[k][:,1],X[k][:,j])[y] for y in Y] for k in list(S)[:40]],0); print('  ',nme,'ours',[round(q[y],3) for y in Y],'theirs',[round(x,3) for x in z])
        # by colour of comparison
        col=np.array([next(float(c['g'])-float(c['r']) for c in C if c['oid_'+b]==k) for k in S]); print('  slope of theirs against colour: corr',round(float(np.corrcoef(col,L[:,0])[0,1]),2),'; nearest 20 stars middle',[round(x,4) for x in np.median(M[:20],0)])
        out[b]=dict(Y=Y,d=[d[y] for y in Y],E=list(E),me=[me[y] for y in Y])
    json.dump(out,open(H/'trend.json','w')); g,r=np.array(out['g']['d']),np.array(out['r']['d']); return out
if __name__=='__main__': main()
