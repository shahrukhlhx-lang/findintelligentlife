# main test of the plan: nights, seasons (from 1 May), ours minus the middle of the other comparison stars
import runpy,pathlib,csv,collections,json,sys,warnings,numpy as np; warnings.simplefilter('ignore'); WHO=sys.argv[1] if len(sys.argv)>1 else 'AB'
D=pathlib.Path(__file__).resolve().parent; N=runpy.run_path(str(D/'slow-net.py')); H,S=N['H'],N['S']; rng=np.random.default_rng(11)
C=list(csv.DictReader(open(D/'slow-comparison.csv'))); K=('hjd','mjd','mag','magerr','chi','sharp','magzp','magzprms','clrcoeff','airmass','limitmag'); X=collections.defaultdict(list)
for f in sorted((H/'raw/zc').glob('*.csv')):
    for r in csv.DictReader(open(f)):
        if int(r['catflags'])==0: X[r['oid']].append([float(r[k]) for k in K])
X={o:np.array(sorted(v)) for o,v in X.items()}
season=lambda m:np.floor((np.asarray(m)-58239)/365.25).astype(int)+2018 # MJD 58239 = 1 May 2018
def nights(v,j=2): n=np.floor(v[:,1]).astype(int); u=np.unique(n); return u,np.array([np.median(v[n==x,j]) for x in u])
def seas(u,y,n=5): s=season(u); return {int(a):y[s==a] for a in np.unique(s) if (s==a).sum()>=n}
def line(x,y): c=np.polyfit(x-np.mean(x),y,1); return c[0]
def loo(x,y): n=len(x); r=y-np.polyval(np.polyfit(x,y,1),x); a=np.sqrt((r**2).sum()/(n-2)/((x-x.mean())**2).sum()); j=np.array([line(np.delete(x,i),np.delete(y,i)) for i in range(n)]); return max(a,np.sqrt((n-1)/n*((j-j.mean())**2).sum()))
def corr(oid,others,Y=None): # season values of one star minus middle of others; also of every other star against the rest
    q=seas(*nights(X[oid])); Y=Y or sorted(q); M={}
    for k in others:
        if k in X:
            z=seas(*nights(X[k]))
            if set(Y)<=set(z): M[k]=[np.median(z[y]) for y in Y]
    ks=list(M); M=np.array([M[k] for k in ks]); M=M-M.mean(1)[:,None]; E=np.median(M,0); me=np.array([np.median(q[y]) for y in Y]); L=np.array([m-np.median(np.delete(M,i,0),0) for i,m in enumerate(M)])
    B=np.array([[np.median(rng.choice(q[y],len(q[y]))) for y in Y] for _ in range(500)])-E
    return np.array(Y,float),me-E,E,L,B,{y:len(q[y]) for y in Y},ks
def main():
    out={}
    for s,go,ro in [z for z in dict.fromkeys((c['star'],c['of_g'],c['of_r']) for c in C) if z[0] in WHO]:
        for b,o in (('g',go),('r',ro)):
            Y,d,E,L,B,n,ks=corr(o,[c['oid_'+b] for c in C if c['of_g']==go]); w=np.ptp(Y); sl=line(Y,d)*w; es=max(loo(Y,d)*w,np.std([line(Y,x)*w for x in B])); R=np.ptp(d); hi,lo=d.argmax(),d.argmin(); eR=np.std(B[:,hi]-B[:,lo]); LS=np.array([line(Y,l)*w for l in L]); LR=np.ptp(L,axis=1)
            print(f'\n## {s} {b} {o} nights {n}\n comparison {len(L)}; ours-theirs {dict(zip(Y.astype(int).tolist(),d.round(3).tolist()))} err {B.std(0).round(3).tolist()}\n theirs {E.round(4).tolist()} spread {(1.4826*np.median(abs(L),0)).round(4).tolist()}')
            print(f' S (line x {w:.0f} yr) {sl:.3f}+-{es:.3f} = {abs(sl)/es:.1f}; as large {int((abs(LS)>=abs(sl)).sum())}, largest {np.sort(abs(LS))[::-1][:4].round(3).tolist()}\n R {R:.3f}+-{eR:.3f} = {R/eR:.1f} ({int(Y[lo])} brightest, {int(Y[hi])} faintest); as large {int((LR>=R).sum())}, largest {np.sort(LR)[::-1][:4].round(3).tolist()} middle {np.median(LR):.3f}')
            for nm,j in(('zero point',6),('colour term',8),('air mass',9),('chi',4),('sharp',5),('limit',10)):
                q=seas(*nights(X[o],j)); T=np.median([[np.median(seas(*nights(X[k],j))[int(y)]) for y in Y] for k in ks[:30]],0); print('  ',nm,'ours',[round(float(np.median(q[int(y)])),3) for y in Y],'theirs',T.round(3).tolist())
            out[f'{s}_{o}_{b}']=dict(Y=Y.tolist(),d=d.tolist(),e=B.std(0).tolist(),E=E.tolist())
    json.dump(out,open(H/'trend.json','w'))
if __name__=='__main__': main()
