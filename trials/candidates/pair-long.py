# 2005 to 2025 on one scale: CRTS (own change only), Pan-STARRS tied to ZTF with the comparison stars, Gaia G tied to ZTF red with the comparison stars
import runpy,pathlib,csv,pickle,collections,numpy as np
D=pathlib.Path(__file__).parent; T_=runpy.run_path(str(D/'pair-trend.py'),run_name='x'); X,ME,phase,ecl,season,mids,line,C=[T_[k] for k in('X','ME','phase','ecl','season','mids','line','C')]; H,N=T_['H'],T_['N']; RA,DE,SID=N['RA'],N['DE'],int(N['SID'])
print('CRTS, seasons August to July')
def crts(p,own=False):
    R=collections.defaultdict(list)
    for r in csv.DictReader(open(p)):
        if r['Blend']=='0' and float(r['Magerr'])<.2: R[r['MasterID']].append((float(r['MJD']),float(r['Mag']),float(r['Magerr'])))
    if not R: return None
    v=np.array(sorted(max(R.values(),key=len))); return v[~ecl(phase(v[:,0]+2400000.5))] if own else v
v=crts(H/'raw/crts_small.csv',True); m=mids(v[:,0],v[:,1],8); s=season(v[:,0]); er={u:1.2533*1.4826*np.median(abs(v[s==u,1]-m[u]))/np.sqrt((s==u).sum()/4) for u in m}; Y=sorted(m); L=[]
for p in sorted((H/'raw/crts').glob('*.csv')):
    c=crts(p); 
    if c is None or abs(np.median(c[:,1])-np.median(v[:,1]))>.7: continue
    k=mids(c[:,0],c[:,1],8)
    if set(Y)<=set(k): L.append([k[y] for y in Y])
L=np.array(L); L-=L.mean(1)[:,None]; E=np.median(L,0); q=np.array([m[y] for y in Y])-E; print(len(v),'points; comparison',len(L)); print(Y); print('ours-theirs',(q-q.mean()).round(3),'error (4 pictures a night counted as one)',[round(er[y],3) for y in Y]); print('level',np.median(v[:,1]),'theirs',E.round(3),'spread',(1.4826*np.median(abs(L-E),0)).round(3)); l=line(dict(zip(Y,q))); print('slope mmag/yr',l[0]*1000,l[1]*1000,'theirs',np.sort([round(line(dict(zip(Y,a-E)))[0]*1000,1) for a in L]))
print('\nPan-STARRS tied to ZTF')
O=collections.defaultdict(list)
for r in csv.DictReader(open(H/'raw/ps1_detection.csv')):
    if float(r['psfFlux'])>0 and float(r['psfQfPerfect'] or 0)>.95: O[(r['objID'],int(r['filterID']))].append((float(r['obsTime']),float(r['ra']),float(r['dec']),8.9-2.5*np.log10(float(r['psfFlux']))))
P1={k:(np.median([x[1] for x in v]),np.median([x[2] for x in v]),np.array([(x[0],x[3]) for x in v])) for k,v in O.items()}
def ps(ra,de,f): return next((v for (o,g),(a,d,v) in P1.items() if g==f and np.hypot((a-ra)*.963,d-de)*3600<1 and len(v)>=4),None)
import json; TR=json.load(open(H/'trend.json'))
for f,b in ((1,'g'),(2,'r')):
    a=ps(RA,DE,f); ph=phase(a[:,0]+2400000.5); d=lambda c:abs((ph-c+.5)%1-.5); o=(d(PH:=T_['PH1']-.016)>.04)&(d(T_['PH2']+.004)>.04); print(b,'points outside (narrow mask)',o.sum(),'of',len(o))
    z=[]
    for c in C:
        w=ps(float(c['ra']),float(c['dec']),f)
        if w is not None and c['oid_'+b] in X: z.append(np.median(w[:,1])-np.median(X[c['oid_'+b]][:,2]))
    z=np.array(z); t=np.median(z); se=1.4826*np.median(abs(z-t)); base=np.median(a[o,1])-t; nights=len(np.unique(np.round(a[o,0]))); print(b,'ZTF scale: Pan-STARRS 2010 to 2014',round(base,3),'nights',nights,'scatter of',len(z),'stars',round(se,3),'| ZTF seasons',dict(zip(TR[b]['Y'],[round(x-e,3) for x,e in zip(TR[b]['me'],TR[b]['E'])])))
print('\nGaia G tied to ZTF red, stars of the comparison list and the look 4 list')
d=pickle.load(open(H/'gaia_epoch.pkl','rb')); si=d['source_id']; F=[r for r in csv.DictReader(open(N['ROOT']/'data/random/s4/g.csv'))]; a=np.array([[float(r['ra']),float(r['dec'])] for r in F]); w=[]
o_=np.argsort(si,kind='stable'); ss=si[o_]
def G(i): b,e=np.searchsorted(ss,[i,i+1]); k=o_[b:e]; t,y=d['g_obs_time'][k]+55197,d['g_flux'][k]; g=np.isfinite(t+y); return t[g],-2.5*np.log10(y[g])
for c in C:
    s=np.hypot((a[:,0]-float(c['ra']))*.963,a[:,1]-float(c['dec']))*3600; i=s.argmin()
    if s[i]<1:
        t,y=G(int(F[i]['source_id']))
        if len(t)>30: w.append((float(F[i]['bp_rp']),np.median(y)-np.median(X[c['oid_r']][:,2])))
w=np.array(w); c=np.polyfit(w[:,0],w[:,1],1); r=w[:,1]-np.polyval(c,w[:,0]); print(len(w),'stars, scatter',1.4826*np.median(abs(r-np.median(r)))); t,y=G(SID); o=~ecl(phase(t+2400000.5)); z=y-np.polyval(c,1.0727); s=season(t); print('Gaia as ZTF red',{int(u):(round(float(np.median(z[o&(s==u)])),3),int((o&(s==u)).sum())) for u in np.unique(s)})
