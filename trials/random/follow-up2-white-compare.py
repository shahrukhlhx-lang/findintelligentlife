# C: second blue star of look 28 against known hot white dwarfs and hot subdwarfs. Run with the environment that has GaiaXPy.
import pickle,pathlib,numpy as np,pandas as pd,csv; from gaiaxpy import calibrate
H=pathlib.Path(__file__).resolve().parents[2]/'data/random/follow-up2'; I=pickle.load(open(H.parent/'follow-up/xp_ids.pkl','rb')); X={k:v for k,v in pickle.load(open(H/'white_xp.pkl','rb')).items() if v}
rows=[]
for k,x in X.items():
    r={'source_id':x['id'],'solution_id':4545785689505005577}
    for b in('bp','rp'):
        co=np.array(x[f'{b}_coefficients.list.element'],float); er=np.array(x[f'{b}_coefficient_errors.list.element'],float); n=len(co); c=x.get(f'{b}_coefficient_correlations.list.element'); r|={f'{b}_basis_function_id':int(I[b]),f'{b}_n_parameters':n,f'{b}_coefficients':co,f'{b}_coefficient_errors':er,f'{b}_coefficient_correlations':np.array(c,float) if c is not None else np.zeros(n*(n-1)//2),f'{b}_n_relevant_bases':int(x[f'{b}_n_relevant_bases']),f'{b}_standard_deviation':float(x[f'{b}_standard_deviation']),f'{b}_relative_shrinking':0.}
    rows.append(r)
lam=np.arange(400,901,10.); c,_=calibrate(pd.DataFrame(rows),sampling=lam,save_file=False,release='dr4',with_correlation=True); print(c.columns.tolist())
S={}
for (k,x),(_,r) in zip(X.items(),c.iterrows()):
    f,e=np.array(r['flux'],float),np.array(r['flux_error'],float); K=np.array(r['correlation'],float); K=K.reshape(len(lam),-1) if K.size==len(lam)**2 else np.eye(len(lam)); S[k]=dict(f=f,C=K*np.outer(e,e),sn=np.median(f/e),info=x['info'])
def ext(w): # Cardelli 1989, R 3.1
    x=1000/w-1.82; a=1+.17699*x-.50447*x**2-.02427*x**3+.72085*x**4+.01979*x**5-.77530*x**6+.32999*x**7; b=1.41338*x+2.28305*x**2+1.07233*x**3-5.38434*x**4-.62251*x**5+5.30260*x**6-2.09002*x**7; return 3.1*a+b
A=ext(lam); EE=np.arange(0,.2501,.01)
def chi(f,C,q,Eq): # f against pattern q whose own dust is Eq
    b=(np.inf,)
    for E in EE:
        m=q['f']*10**(-.4*(E-Eq)*A); t=10**(-.4*(E-Eq)*A); s=np.median(f)/np.median(m); V=C+s*s*q['C']*np.outer(t,t)+np.diag((.01*f)**2); W=np.linalg.inv(V); k=(m@W@f)/(m@W@m); d=f-k*m; x=d@W@d
        if x<b[0]: b=(x,E)
    return b
R={k:v for k,v in S.items() if v['info']}; g={k:v['info'][0]['group'] for k,v in R.items()}; Eq={k:float(v['info'][0]['E(B-V)']) for k,v in R.items()}
def judge(f,C,leave=None):
    o=sorted((*chi(f,C,R[k],Eq[k]),k) for k in R if k!=leave); return o
def verdict(o):
    m={G:min([x[0] for x in o if g[x[2]]==G]) for G in set(g.values())}; w=min(m,key=m.get); return w,max(m.values())-min(m.values()),sum(g[x[2]]==w for x in o[:5])
print('signal to noise per 10 nm',{k:round(v['sn'],1) for k,v in S.items()}); B=S['blue2']; o=judge(B['f'],B['C']); w,d,n=verdict(o); print(f'\nsecond blue star, {len(lam)} numbers: best group {w}, better by {d:.1f}, {n} of the best 5')
for x,E,k in o: i=R[k]['info'][0]; print('  chi2 %.1f dust %.2f  %s %s Teff %s logg %s %s G %s'%(x,E,k[:22],g[k],i['Teff'],i['logg'],i['class'],i['G']))
o0=judge(S['blue0']['f'],S['blue0']['C']); print('first blue star (13 times brighter; for comparison):',verdict(o0),[(round(x[0]),g[x[2]],x[2][:12]) for x in o0[:4]])
rng=np.random.default_rng(28); L=np.linalg.cholesky(B['C']+1e-12*np.trace(B['C'])*np.eye(len(lam))/len(lam)); T={G:[0,0,0,0] for G in set(g.values())}; print('\nknown stars with the noise of star 2, each left out once, 100 tries')
for k in R:
    s=np.median(B['f'])/np.median(R[k]['f']); t=10**(-.4*(.12-Eq[k])*A); ok=lim=wr=0
    for _ in range(100): v,d,n=verdict(judge(R[k]['f']*s*t+L@rng.standard_normal(len(lam)),B['C'],k)); ok+=v==g[k]; lim+=(v==g[k])&(d>=10)&(n>=4); wr+=(v!=g[k])&(d>=10)&(n>=4)
    print('  ',k[:22],g[k],R[k]['info'][0]['Teff'],'right',ok,'right by the limit',lim,'wrong by the limit',wr); q=T[g[k]]; q[0]+=1; q[1]+=ok; q[2]+=lim; q[3]+=wr
print({G:(q[0],'right %',q[1]/q[0],'by limit',q[2]/q[0],'wrong by limit',q[3]/q[0]) for G,q in T.items()})
p,pe,G_=.2479,.1612,18.882
for E in(0,.186):
    for M in(8,8.5,9,9.5,10): q=100*10**((M-G_+2.95*E)/5); print(f'dust {E}, true brightness {M}: parallax {q:.2f}, {(q-p)/pe:.1f} errors away',end=' | ')
    print()
print('\nADDED LATER: if star 2 were the twin of a known star (its true brightness from its own parallax), what parallax should it have? and how many errors is the measured one away; second number: errors made 1.5 times larger')
for k in R:
    d=R[k]['info'][1]; i=R[k]['info'][0]; q,qe,G0=float(d['parallax'])+.04,float(d['parallax_error']),float(d['phot_g_mean_mag']); M=G0+5*np.log10(q/100)-2.95*Eq[k]; r=[]
    for E in(0,.186): w=100*10**((M-18.882+2.95*E)/5); r+=[round(w,2),round((w-p-.04)/np.hypot(pe,w*qe/q),1),round((w-p-.04)/np.hypot(1.5*pe,w*qe/q),1)]
    print('  ',k[:22],g[k],'M_G %.1f'%M,'no dust',r[:3],'dust 0.186',r[3:])
