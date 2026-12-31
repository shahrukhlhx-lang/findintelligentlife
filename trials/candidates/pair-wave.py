# ADDED after the season waves in pair-depth.py were seen: is there one rotation wave, does it have the same phase in green and red, does its size change? Also Gaia G and a free period.
import runpy,pathlib,pickle,numpy as np
D=pathlib.Path(__file__).parent; Q=runpy.run_path(str(D/'pair-depth.py'),run_name='x'); B,slow,phase,ecl,season,H,N=Q['B'],Q['slow'],Q['phase'],Q['ecl'],Q['season'],Q['t_']['H'],Q['t_']['N']; P,T0=Q['P'],Q['T0']; rng=np.random.default_rng(7)
def data(b):
    if b in 'gr': v=B[b]; o=~ecl(phase(v[:,0])); v=v[o]; return v[:,0]-2400000.5,v[:,2]-slow(b,v[:,1])[0],np.hypot(v[:,3],.01)
    d=pickle.load(open(H/'gaia_epoch.pkl','rb')); k=d['source_id']==int(N['SID']); t,y,e=[d[c][k] for c in('g_obs_time','g_flux','g_flux_error')]; g=np.isfinite(t+y); t,y,e=t[g]+55197,-2.5*np.log10(y[g]),1.0857*(e/y)[g]; o=~ecl(phase(t+2400000.5)); j=np.argsort(t[o]); return t[o][j],(y[o]-np.median(y[o]))[j],np.hypot(e[o],.008)[j]
def one(t,y,e,P):
    x=2*np.pi*(t-T0)/P; A=np.c_[np.ones(len(t)),np.cos(x),np.sin(x)]/e[:,None]; c=np.linalg.lstsq(A,y/e,rcond=None)[0]; r=y/e-A@c; C=np.linalg.inv(A.T@A)*max(1,(r@r)/(len(t)-3)); a=np.hypot(c[1],c[2]); return a,np.sqrt((c[1]**2*C[1,1]+c[2]**2*C[2,2])/a**2),(np.arctan2(c[2],c[1])/2/np.pi)%1,1-(r@r)/(((y/e-np.average(y,weights=e**-2.)/e)**2).sum())
G={b:data(b) for b in ('g','r','G')}
print('season, colour, points, half swing, error, phase of the faintest moment, share explained, chance (1000 shuffles of single points)')
for b,(t,y,e) in G.items():
    s=season(t)
    for u in np.unique(s):
        k=(s==u)&(abs(y)<.15)
        if k.sum()<9 or len(np.unique(np.round(t[k])))<8: continue
        a=one(t[k],y[k],e[k],P); m=np.array([one(t[k],z,e[k],P)[3] for z in (rng.permutation(y[k]) for _ in range(1000))]); print(u,b,k.sum(),*[round(float(x),4) for x in a],'chance',(m>=a[3]).mean())
print('\nfree period 3.2 to 9 days, seasons 2023 and 2024, g and r together, one wave with free size in each colour and season')
f=np.linspace(1/9,1/3.2,4000)
for u in ((2023,),(2024,),(2020,)):
    p=np.zeros(len(f)); n=0
    for b in 'gr':
        t,y,e=G[b]; k=np.isin(season(t),u)&(abs(y)<.15); n+=k.sum()
        if k.sum()<8: continue
        p+=np.array([one(t[k],y[k],e[k],1/x)[3] for x in f])*k.sum()
    p/=n; i=np.argsort(-p); s=[]
    for j in i:
        if all(abs(f[j]-x)>.006 for x in s): s.append(f[j])
        if len(s)==5: break
    print(u,n,[(round(1/x,3),round(float(p[np.argmin(abs(f-x))]),3)) for x in s],'at orbit',round(float(p[np.argmin(abs(f-1/P))]),3))
