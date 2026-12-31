# Pan-STARRS single epochs and NEOWISE half-years: ours minus neighbours
import runpy,pathlib,csv,numpy as np,collections
D=pathlib.Path(__file__).parent; T_=runpy.run_path(str(D/'pair-trend.py'),run_name='x'); phase,ecl,season,line=[T_[k] for k in('phase','ecl','season','line')]; H=T_['H']; N=T_['N']; RA,DE=N['RA'],N['DE']
B='grizy'; A=[{k:float(v or 'nan') for k,v in r.items()} for r in csv.DictReader(open(H/'raw/ps1_detection.csv'))]
ob=collections.defaultdict(lambda:collections.defaultdict(list)); pos=collections.defaultdict(list)
for r in A:
    if r['psfFlux']>0 and r['psfQfPerfect']>.95: ob[int(r['objID'])][int(r['filterID'])].append((r['obsTime'],8.90-2.5*np.log10(r['psfFlux']),1.0857*r['psfFluxErr']/r['psfFlux'])); pos[int(r['objID'])].append((r['ra'],r['dec']))
P_={i:np.median(np.array(v),0) for i,v in pos.items()}; me=[i for i,p in P_.items() if np.hypot((p[0]-RA)*.963,p[1]-DE)*3600<1.2]; print('PS1 objects',len(P_),'ours',[(i,{k:len(v) for k,v in ob[i].items()}) for i in me]); me=max(me,key=lambda i:sum(map(len,ob[i].values())))
print('neighbours within 15 arcsec',[(round(float(np.hypot((p[0]-RA)*.963,p[1]-DE)*3600),1),{B[k-1]:round(float(np.median([x[1] for x in v])),2) for k,v in ob[i].items()}) for i,p in P_.items() if 1.2<np.hypot((p[0]-RA)*.963,p[1]-DE)*3600<15 and sum(map(len,ob[i].values()))>8])
for k in range(1,6):
    v=np.array(sorted(ob[me][k])); 
    if not len(v): continue
    m=np.median(v[:,1]); C=[np.array(sorted(ob[i][k])) for i in ob if i!=me and len(ob[i][k])>=5 and abs(np.median([x[1] for x in ob[i][k]])-m)<1.0]
    ph=phase(v[:,0]+2400000.5); o=ecl(ph); q=[]
    for t,y,e in v: # shift of the picture: neighbours at the same moment against their own middle
        z=[c[abs(c[:,0]-t)<2e-4,1][0]-np.median(c[:,1]) for c in C if (abs(c[:,0]-t)<2e-4).any()]; q.append((np.median(z) if len(z)>3 else np.nan,len(z)))
    print(B[k-1],'middle outside',round(float(np.median(v[~o,1]-np.nan_to_num(np.array(q)[~o,0]))),3) if (~o).any() else '',[(round(t),'E' if x else '',round(y-(s if s==s else 0),3),round(e,3),n) for (t,y,e),x,(s,n) in zip(v,o,q)])
print('\nNEOWISE')
R=[r for r in csv.DictReader(open(H/'raw/neowise.csv')) if r['w1sigmpro'] and int(r['qual_frame'])>0 and float(r['qi_fact'])>0 and r['moon_masked'][0]=='0' and r['cc_flags'][0]=='0' and float(r['saa_sep'])>0]
a=np.array([[float(r['ra']),float(r['dec']),float(r['mjd']),float(r['w1mpro']),float(r['w1sigmpro'])] for r in R]); print(len(a))
def at(r,d): k=np.hypot((a[:,0]-r)*.963,a[:,1]-d)*3600<2.5; return a[k]
def half(v,out=None): h=np.round((v[:,2]-56990)/182.6).astype(int); k=np.ones(len(v),bool) if out is None else out; return {int(u):(np.average(v[(h==u)&k,3],weights=v[(h==u)&k,4]**-2.),(v[(h==u)&k,4]**-2.).sum()**-.5,int(((h==u)&k).sum())) for u in np.unique(h) if ((h==u)&k).sum()>=4}
v=at(RA,DE); print('ours: points',len(v)); ho=half(v,~ecl(phase(v[:,2]+2400000.5)))
# neighbours: from the ZTF comparison list and red list by position; W1 14.3 to 15.2
import pickle; Z=pickle.load(open(H/'objects.pkl','rb'))['314212200006514']; L=[]
for r in Z:
    if np.hypot((r['ra']-RA)*.963,r['dec']-DE)<.115 and r['medianmag']<18.2:
        c=at(r['ra'],r['dec']); 
        if len(c)>120 and 14.2<np.median(c[:,3])<15.3 and np.hypot((r['ra']-RA)*.963,r['dec']-DE)>.002: 
            n=half(c); 
            if set(ho)<=set(n): L.append([n[u][0] for u in ho])
L=np.array(L); L-=L.mean(1)[:,None]; E=np.median(L,0); q=np.array([ho[u][0] for u in ho])-E; w=[ho[u][1] for u in ho]; print('comparison',len(L)); print([(round(56990+u*182.6),round(float(x-q.mean()),3),round(float(s),3),ho[u][2]) for u,x,s in zip(ho,q,w)])
x=np.array(list(ho))/2.; 
def fit(q,k): A_=np.c_[np.ones(k.sum()),x[k]-x[k].mean()]/np.array(w)[k,None]; c=np.linalg.lstsq(A_,q[k]/np.array(w)[k],rcond=None)[0]; s=np.sqrt(np.linalg.inv(A_.T@A_)[1,1]); r=((q[k]/np.array(w)[k]-A_@c)**2).sum()/(k.sum()-2); return c[1]*1000,s*1000*max(1,r**.5),r
k=np.array([56990+u*182.6>58050 for u in ho]); print('W1 slope mmag/yr from 2017.9',fit(q,k),'all years',fit(q,x>-9)); c=[fit(l-E,k)[0] for l in L]; print('neighbours spread of slopes',1.4826*np.median(np.abs(c)))
