# Gaia DR4 G, BP, RP of our star outside the eclipses, by season, minus stars of like brightness and colour in the same data block (within the look 4 field)
import runpy,pathlib,pickle,csv,numpy as np
D=pathlib.Path(__file__).parent; T_=runpy.run_path(str(D/'pair-trend.py'),run_name='x'); phase,ecl,season,line=[T_[k] for k in('phase','ecl','season','line')]; H=T_['H']; N=T_['N']; SID=int(N['SID'])
d=pickle.load(open(H/'gaia_epoch.pkl','rb')); s=d['source_id']; F={int(r['source_id']):r for r in csv.DictReader(open(N['ROOT']/'data/random/s4/g.csv'))}
def f(r,k): return float(r[k] or 'nan')
me=F[SID]; near=[i for i,r in F.items() if abs(f(r,'phot_g_mean_mag')-16.77)<.5 and abs(f(r,'bp_rp')-1.073)<.25 and i!=SID and f(r,'ruwe')<1.4]
o=np.argsort(s,kind='stable'); ss=s[o]
def curve(i,b):
    a,e=np.searchsorted(ss,[i,i+1]); k=o[a:e]; t=d[b+'_obs_time'][k]; y=d[b+'_flux'][k]; z=d[b+'_flux_error'][k]; g=np.isfinite(t+y+z)&(y>0); j=np.argsort(t[g]); return t[g][j],-2.5*np.log10(y[g][j]),1.0857*(z/y)[g][j]
def mids(S,y,n): return {int(u):(float(np.median(y[S==u])),int((S==u).sum())) for u in np.unique(S) if (S==u).sum()>=n}
near=[i for i in near if len(curve(i,'g')[0])>30]; print('comparison stars',len(near))
for b in ('g','bp','rp'):
    t,y,e=curve(SID,b); x=t+2455197.5; out=~ecl(phase(x)); S=season(x-2400000.5); 
    if b=='g': print('phase check: points in eclipse',(~out).sum(),'last',(x[-1]-2400000.5))
    m=mids(S[out],y[out],3); Y=sorted(m); L=[]
    for i in near:
        a=curve(i,b); n=mids(season(a[0]+55197),a[1],3)
        if set(Y)<=set(n): L.append([n[u][0] for u in Y])
    L=np.array(L); L-=L.mean(1)[:,None]; E=np.median(L,0); q=np.array([m[u][0] for u in Y])-E; q-=q.mean(); W=L-E; c=[line(dict(zip(Y,w)))[0]*1000 for w in W]
    sl=line(dict(zip(Y,q))); print(b,'seasons',Y,'points',[m[u][1] for u in Y],'typical error',round(float(np.median(e)),4),'\n  ours-theirs',q.round(4),'\n  theirs',E.round(4),'spread',(1.4826*np.median(abs(W),0)).round(4),'\n  slope',round(sl[0]*1000,1),'+-',round(sl[1]*1000,1),'mmag/yr; stars',len(L),'as steep',int((np.abs(c)>=abs(sl[0]*1000)).sum()),'spread of slopes',round(1.4826*np.median(np.abs(c)),2))
    if b=='g':
        for u in np.unique(S): k=(S==u)&out; print('   ',u,[(round(float(a)),round(float(v-np.median(y[out])),3)) for a,v in zip(x[k]-2400000.5,y[k])])
