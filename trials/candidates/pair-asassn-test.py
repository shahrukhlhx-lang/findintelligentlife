# Plan: pair-asassn-plan.md. Without words: trial on the comparison stars, our file is not opened. "--ours": the test, run once.
# Decided while writing, before our brightness was read: "30 points in at least 3 seasons" = 30 or more in each of 3 or more seasons; s06 has no ZTF green value, so its g comes from Gaia G and colour with the line of the other ten;
# season 2026 is not used (unfinished); a leave-out error is the jackknife error; "found" = above 3 errors.
import csv,pathlib,runpy,io,contextlib,sys,warnings,numpy as np
warnings.filterwarnings('ignore')
D=pathlib.Path(__file__).parent; A=D.parents[1]/'data/candidates/pair/asassn'; av=sys.argv; sys.argv=['x']
with contextlib.redirect_stdout(io.StringIO()): Q=runpy.run_path(str(D/'pair-ztf-lists-test.py'),run_name='x')
sys.argv=av; ecl,season=Q['ecl'],Q['season']; YS=np.arange(2018,2026); K=2.5/np.log(10)
def gmag(n):
    v=[(float(r['medianmag']),int(r['ngoodobsrel'])) for r in csv.DictReader(open(A/f'ztfobj_{n}.csv')) if r['filtercode']=='zg' and int(r['ngoodobsrel'])>50]
    return max(v,key=lambda x:x[1])[0] if v else None
S={'s%02d'%int(r['nr']):(float(r['G']),float(r['bp_rp'])) for r in csv.DictReader(open(D/'pair-asassn-stars.csv'))}
N=sorted(p.stem for p in (A/'zip1/asassn-comparison').glob('s*.csv')); G={n:gmag(n) for n in N}; k=[n for n in N if G[n]]; pf=np.polyfit([S[n][1] for n in k],[G[n]-S[n][0] for n in k],1)
for n in N:
    if not G[n]: G[n]=S[n][0]+np.polyval(pf,S[n][1]); print(n,'g from Gaia:',round(G[n],2))
F0=lambda g: 3631e3*10**(-.4*g)
def read(f,mine=False):
    r=[x for x in csv.DictReader(open(f)) if x['Filter']=='g']; t=np.array([float(x['HJD'])-2400000.5 for x in r]); c=np.array([x['Camera'] for x in r]); lim,fw,fl,e=[np.array([float(str(x[q]).lstrip('>')) for x in r]) for q in('Limit','FWHM','flux(mJy)','flux_err')]
    k=(lim>16)&(fw<2.5)&(e>0); k&=e<=np.percentile(e[k],95)
    if mine: k&=~ecl(t)
    s=season(t); k&=(s>=2018)&(s<=2025); return t[k],c[k],lim[k],fw[k],fl[k],e[k],s[k],len(r)
def solve(d,drop_cam=None):
    t,c,lim,fw,fl,e,s,_=d; cams=[u for u in np.unique(c) if u!=drop_cam and sum(((c==u)&(s==y)).sum()>=30 for y in YS)>=3]
    if not cams: return None
    k=np.isin(c,cams); has=[y for y in YS if (k&(s==y)).sum()>=30]
    if len(has)<8: return None
    seen={cams[0]}; grow=True # are all cameras tied together by common seasons?
    se={u:{y for y in YS if ((c==u)&(s==y)).sum()>=30} for u in cams}
    while grow: new={u for u in cams if u not in seen and any(se[u]&se[v] for v in seen)}; seen|=new; grow=bool(new)
    if len(seen)<len(cams): return None
    X=np.c_[np.array([c[k]==u for u in cams]).T.astype(float),np.array([s[k]==y for y in YS[1:]]).T.astype(float)]; w=1/e[k]
    b=np.linalg.lstsq(X*w[:,None],fl[k]*w,rcond=None)[0]; return np.r_[0,b[len(cams):]],cams,float(np.average(fl[k],weights=w**2))
def slope(y): y=np.asarray(y); return -np.polyfit(YS,y,1)[0]*7*K
def lerr(y):
    q=np.polyfit(YS,y,1); r=y-np.polyval(q,YS); a=np.sqrt((r**2).sum()/6/((YS-YS.mean())**2).sum())*7*K; j=np.array([-np.polyfit(np.delete(YS,i),np.delete(y,i),1)[0]*7*K for i in range(8)]); return max(a,np.sqrt(7/8*((j-j.mean())**2).sum()))
def plant(d,g,m,size=1): d=list(d); d[4]=d[4]-size*F0(g)*(1-10**(-.4*m*(d[0]-season_mid(2018))/(7*365.25))); return tuple(d)
def season_mid(y): return 58331+365.25*(y-2018)+182
def rel(d,g,**a): r=solve(d,**a); return None if r is None else (r[0]-r[0].mean())/F0(g)
C={n:read(A/f'zip1/asassn-comparison/{n}.csv') for n in N}; R={n:rel(C[n],G[n]) for n in N}
bad=[n for n in N if R[n] is None]; use=[n for n in N if n not in bad]; print('comparison stars usable',len(use),'not tied together:',bad)
def against(y,not_n=None): return y-np.median([R[n] for n in use if n!=not_n],0)
Dc={n:slope(against(R[n],n)) for n in use}; spread=1.4826*np.median(abs(np.array(list(Dc.values()))-np.median(list(Dc.values()))))
def camerr(d,g,not_n=None):
    cams=solve(d)[1]; v=[]
    for u in cams:
        r=rel(d,g,drop_cam=u)
        if r is not None: v.append(slope(against(r,not_n)))
    v=np.array(v); return np.sqrt((len(v)-1)/len(v)*((v-v.mean())**2).sum()) if len(v)>1 else np.inf
def full(d,g,not_n=None):
    y=against(rel(d,g),not_n); a=[lerr(y),camerr(d,g,not_n),spread]; return slope(y),max(a),a,y
def half(d,g,not_n=None): # without the worse half of the nights, by limit; the comparison stars the same
    def cut(q):
        n=np.floor(q[0]); u=np.unique(n); m=np.array([np.median(q[2][n==x]) for x in u]); k=np.isin(n,u[m>=np.median(m)]); return tuple(x[k] if isinstance(x,np.ndarray) else x for x in q)
    r=[rel(cut(C[n]),G[n]) for n in use if n!=not_n]; r=[x for x in r if x is not None]; y=rel(cut(d),g); return None if y is None or len(r)<8 else slope(y-np.median(r,0))
if __name__=='__main__':
    for n in use:
        o=solve(C[n]); a=full(C[n],G[n],n); print(n,f'g {G[n]:.2f} points {len(C[n][0])} cameras {len(o[1])} mean/expected flux {o[2]/F0(G[n]):.2f} change {a[0]:+.3f} error {a[1]:.3f} (line, camera, spread {np.round(a[2],3)})')
    print('spread of the changes',round(spread,3))
    for m in (.05,.10):
        z=[full(plant(C[n],G[n],m),G[n],n) for n in use]; print(f'planted {m}: middle change {np.median([a[0] for a in z]):+.3f}, found above 3 errors {sum(a[0]>3*a[1] for a in z)} of {len(z)}')
    cf=np.median([solve(C[n])[2]/F0(G[n]) for n in use]); print('flux of the comparison stars against the expected, middle',round(cf,2)) # added after a check by another AI agent, before our brightness was read
    for size in (1,cf):
        for m in (0,.05,.10):
            z=[full(plant(read(A/f'zip1/asassn-comparison/{n}.csv',True),G[n],m,size),G[n],n) for n in use]; print(f'like ours, eclipse nights out, planted {m} at {size:.2f} of the flux: middle {np.median([a[0] for a in z]):+.3f}, above 3 errors {sum(a[0]>3*a[1] for a in z)} of {len(z)}')
    if '--ours' in sys.argv:
        g=gmag('ours'); d=read(A/'ours.csv',True); o=solve(d)
        if o is None: print('OURS: cameras not tied together. TOO ROUGH'); sys.exit()
        D_,E,a,y=full(d,g); h=half(d,g); ratio=o[2]/F0(g); Z,Ze=.108,.029; none=not any(abs(v)>=D_ for v in Dc.values())
        print('\nOURS points',len(d[0]),'cameras',o[1],'mean/expected flux',round(ratio,2)); print('season middles of limit and star width',[(int(q),round(float(np.median(d[2][d[6]==q])),2),round(float(np.median(d[3][d[6]==q])),2)) for q in YS])
        print('season values, ours minus comparison, mag (+ fainter)',np.round(-(y-y[0])*K,3)); print(f'D {D_:+.3f} +- {E:.3f} (line, camera, spread {np.round(a,3)}); without the worse half of the nights {h}; upper 95% {D_+1.645*E:.3f}; divided by {cf:.2f} (information only) {D_/cf:+.3f} +- {E/cf:.3f}; ZTF {Z} +- {Ze}; comparison stars as much {sum(abs(v)>=D_ for v in Dc.values())}')
        ans='TOO ROUGH' if h is None or abs(h-D_)>E else 'SUPPORTS ZTF' if D_>3*E and abs(D_-Z)<2*np.hypot(E,Ze) and none else 'FADING SEEN, SIZE DIFFERS' if D_>3*E and none else 'SPEAKS AGAINST IT' if (D_+1.645*E)/cf<.054 and E/cf<.03 else 'TOO ROUGH'
        if ans!='TOO ROUGH' and not 1/1.5<ratio<1.5: ans+=' -> only a HINT (neighbour light)'
        print('ANSWER:',ans)
