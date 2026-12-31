# Gaia DR4 light of B by season against like stars of its block; colour of the changes in BP, RP for A and B; size of the 0.2618 d wave in Gaia
import runpy,pathlib,pickle,warnings,numpy as np; warnings.simplefilter('ignore')
D=pathlib.Path(__file__).resolve().parent; T=runpy.run_path(str(D/'slow-trend.py'),run_name='x'); season,line,loo,S,H,N=[T[k] for k in('season','line','loo','S','H','N')]
d=pickle.load(open(H/'gaia_B.pkl','rb')); s=d['source_id']; o=np.argsort(s,kind='stable'); ss=s[o]; me=int(S['B']['sid']); u,i0,n=np.unique(ss,return_index=True,return_counts=True)
def cur(i): k=o[i0[i]:i0[i]+n[i]]; t,g,e,b,r=[np.array(d[c][k],float) for c in('g_obs_time','g_flux','g_flux_error','bp_flux','rp_flux')]; q=np.isfinite(t+g)&(g>0); j=np.argsort(t[q]); return [x[q][j] for x in(t+55197,g,e,b,r)]
F={int(u[i]):cur(i) for i in range(len(u)) if n[i]>=25}; print('stars in block with 25 or more',len(F)); mag=lambda f:-2.5*np.log10(f)
md={k:(np.median(mag(v[1])),np.nanmedian(mag(v[3]))-np.nanmedian(mag(v[4]))) for k,v in F.items()}; m0,c0=md[me]; near=[k for k,v in md.items() if k!=me and abs(v[0]-m0)<.7 and abs(v[1]-c0)<.4]; print('ours G flux mag',m0,'colour (raw)',c0,'like stars',len(near))
def sm(v,Y=None):
    q=np.floor(v[0]).astype(int); a=np.unique(q); y=np.array([np.median(mag(v[1][q==x])) for x in a]); z=season(a); return {int(w):(float(np.median(y[z==w])),int((z==w).sum()),float(1.2533*np.std(y[z==w])/(z==w).sum()**.5)) for w in np.unique(z) if (z==w).sum()>=3}
a=sm(F[me]); L=[]
for k in near:
    b=sm(F[k]); 
    if set(a)<=set(b): L.append([b[y][0] for y in a])
L=np.array(L); L-=L.mean(1)[:,None]; E=np.median(L,0); W=L-E; y=np.array([v[0] for v in a.values()])-E; y-=y.mean(); print('seasons',{k:(round(float(z),4),v[1],round(v[2],4)) for (k,v),z in zip(a.items(),y)},'\ncomparison',len(L),'theirs',E.round(4),'spread',(1.4826*np.median(abs(W),0)).round(4)); print('range ours',np.ptp(y).round(4),'as large',(np.ptp(W,axis=1)>=np.ptp(y)).sum(),'largest',np.sort(np.ptp(W,axis=1))[::-1][:4].round(3))
Y=np.array(list(a),float); print('slope mmag/yr',1000*line(Y,y),'+-',1000*loo(Y,y))
def wave(t,y,P): x=2*np.pi*(t-58000)/P; A=np.c_[np.ones(len(t)),np.cos(x),np.sin(x),np.cos(2*x),np.sin(2*x)]; c,*_=np.linalg.lstsq(A,y,rcond=None); r=y-A@c; return np.hypot(c[1],c[2]),(np.arctan2(c[2],c[1])/2/np.pi)%1,1-(r@r)/((y-y.mean())**2).sum(),np.std(r)
for nm,v in(('B',F[me]),('A',None)):
    if v is None:
        a1=pickle.load(open(N['ROOT']/'data/random/follow-up/look2_EpochPhotometry.pkl','rb')); a2=pickle.load(open(H/'gaia_A.pkl','rb')); g=np.array(a1['g_flux'],float); k=np.isfinite(g); v=[np.array(a1['g_obs_time'],float)[k]+55197,g[k],None,np.array(a2['bp_flux'],float)[k],np.array(a2['rp_flux'],float)[k]]
    x=mag(v[1]); print('\n##',nm,'points',len(x),'scatter G',x.std().round(4)); 
    for lab,z in(('BP',mag(v[3])),('RP',mag(v[4]))):
        q=np.isfinite(z); a_,b_=x[q]-np.median(x[q]),z[q]-np.median(z[q]); g=abs(b_)<.4; f=np.polyfit(a_[g],b_[g],1); bs=[np.polyfit(a_[g][h],b_[g][h],1)[0] for h in (np.random.default_rng(i).integers(0,g.sum(),g.sum()) for i in range(500))]; print('  ',lab,'change per change in G',f[0].round(3),'+-',np.std(bs).round(3),'corr',np.corrcoef(a_[g],b_[g])[0,1].round(3))
    P=S[nm]['P']; w=season(v[0]); q=x-np.array([np.median(x[w==i]) for i in w]); print('   wave at the known period, all years, seasons levelled: half swing, phase, explained, rest',np.round(wave(v[0],q,P),4))
    ff=np.linspace(.05,8,60000); pw=np.zeros(len(ff)); 
    for i in range(0,len(ff),4000): c=np.exp(-2j*np.pi*np.outer(ff[i:i+4000],v[0]-57000)); pw[i:i+4000]=abs(c@(q-q.mean()))
    j=np.argsort(-pw)[:5]; print('   strongest periods',(1/ff[j]).round(5))
