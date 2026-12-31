# how usual: 15 + 15 nearest turning spotted dwarfs (ASAS-SN ROT, period under 10 d, G 12.6 to 15, BP-RP 1.2 to 1.9, M_G fainter than 4.8), green ZTF light, each with up to 7 comparison stars of its own quadrant. Changed against the plan: green only, to save data
import runpy,pathlib,csv,io,pickle,math,sys,warnings,numpy as np; warnings.simplefilter('ignore')
D=pathlib.Path(__file__).resolve().parent; T=runpy.run_path(str(D/'slow-trend.py'),run_name='x'); N=T['N']; get,tap,IRSA,H,S,total=[N[k] for k in('get','tap','IRSA','H','S','total')]; season,line,loo=T['season'],T['line'],T['loo']; rng=np.random.default_rng(3)
f=lambda r,k:float(r[k] or 'nan'); P=D/'slow-usual.csv'
if not P.exists():
    C=[]
    for s,R in pickle.load(open(H/'usual.pkl','rb')):
        q=[r for r in R if f(r,'Per')<10 and 12.6<f(r,'Gmag')<15 and 1.2<f(r,'BP-RP')<1.9 and f(r,'Gmag')+5*math.log10(max(f(r,'Plx'),1e-3)/100)>4.8 and f(r,'_r')>.02 and float(r['DEJ2000'])>-25]
        q.sort(key=lambda r:f(r,'_r')); C+=[(s,r['ASASSN-V'],r['RAJ2000'],r['DEJ2000'],r['Gmag'],r['BP-RP'],r['Per'],r['Amp'],r['_r']) for r in q[:22]]; print(s,len(q))
    csv.writer(open(P,'w')).writerows([('near','name','ra','de','G','bprp','per','amp','deg')]+C)
out=[]; got={'A':0,'B':0}
for i,c in enumerate(csv.DictReader(open(P))):
    if got[c['near']]>=15: continue
    if total()>141e6: print('own limit 141 MB'); break
    ra,de=float(c['ra']),float(c['de'])
    a=tap(IRSA,f'us/{i:02d}_obj.csv',f"SELECT oid,ra,dec,ngoodobsrel,medianmag FROM ztf_objects_dr24 WHERE CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{ra},{de},0.3))=1 AND filtercode='zg' AND ngoodobsrel>120 AND medianmag BETWEEN 12.7 AND 16.5",timeout=200)
    if a is None: print(i,'no answer',flush=True); continue
    L=[dict(oid=r['oid'],d=math.hypot((float(r['ra'])-ra)*math.cos(math.radians(de)),float(r['dec'])-de)*3600,n=float(r['ngoodobsrel']),m=float(r['medianmag'])) for r in csv.DictReader(io.StringIO(a))]
    me=[r for r in L if r['d']<3]
    if not me: print(i,c['name'],'not in ZTF green',flush=True); continue
    me=max(me,key=lambda r:r['n']); K=sorted([r for r in L if r['d']>10 and r['oid'][:-8]==me['oid'][:-8] and r['n']>.7*me['n'] and abs(r['m']-me['m'])<1],key=lambda r:r['d'])[:7]
    if len(K)<4: print(i,c['name'],'comparison',len(K),flush=True); continue
    b=get('https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves',f'us/{i:02d}.csv',[('ID',r['oid']) for r in [me]+K]+[('FORMAT','CSV'),('BAD_CATFLAGS_MASK','32768')],timeout=200)
    if b is None: print(i,'no curves'); continue
    X={}
    for r in csv.DictReader(io.StringIO(b.decode())): 
        if int(r['catflags'])==0: X.setdefault(r['oid'],[]).append((float(r['hjd']),float(r['mjd']),float(r['mag'])))
    X={o:np.array(sorted(v)) for o,v in X.items()}; Q={o:T['seas'](*T['nights'](v)) for o,v in X.items()}; Y=sorted(Q.get(me['oid'],{})); KK=[r['oid'] for r in K if r['oid'] in Q and set(Y)<=set(Q[r['oid']])]
    if len(Y)<5 or len(KK)<4: print(i,c['name'],'seasons',len(Y),'comparison',len(KK),flush=True); continue
    M=np.array([[np.median(Q[o][y]) for y in Y] for o in KK]); M-=M.mean(1)[:,None]; E=np.median(M,0); d=np.array([np.median(Q[me['oid']][y]) for y in Y])-E; W=np.array([m-np.median(np.delete(M,j,0),0) for j,m in enumerate(M)]); B=np.array([np.ptp([np.median(rng.choice(Q[me['oid']][y],len(Q[me['oid']][y]))) for y in Y]-E) for _ in range(200)]); w=Y[-1]-Y[0]; y_=np.array(Y,float); got[c['near']]+=1
    out.append((c['near'],c['name'],float(c['bprp']),float(c['per']),float(c['amp']),me['m'],Y[0],Y[-1],len(KK),round(np.ptp(d),3),round(B.std(),3),round(line(y_,d)*w,3),round(loo(y_,d)*w,3),round(float(np.median(np.ptp(W,axis=1))),3))); print(i,*out[-1],round(total()/1e6,1),flush=True)
csv.writer(open(H/'usual-result.csv','w')).writerows([('near','name','bprp','per','amp','g','first','last','ncomp','R','eR','S','eS','R_comp')]+out)
