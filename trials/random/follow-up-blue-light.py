# blue stars of look 28: Gaia DR4 G light. Scatter against stars as bright in the same row group, direction of pass, rhythm 0.1 to 300 cycles a day with 1,000 shuffles.
import runpy,pathlib,numpy as np,pickle,csv
D=pathlib.Path(__file__).parent; V=runpy.run_path(str(D/'follow-up-look2-velocity.py'),run_name='x'); gls=V['gls']; H=V['H']; S=V['S']; rng=np.random.default_rng(28)
R=list(csv.DictReader(open(H/'raw/scan_all.csv'))); q=lambda k:np.array([float(r[k]) for r in R])
ST=np.r_[q('bjd_fov1'),q('bjd_fov2')]; SA=np.r_[q('scan_angle_fov1'),q('scan_angle_fov2')]; SR=np.r_[q('ra_fov1'),q('ra_fov2')]; SD=np.r_[q('dec_fov1'),q('dec_fov2')]
def angle(t,ra,de): # as in figures.py
    s=np.hypot((SR-ra)*np.cos(np.radians(de)),SD-de); o=[]
    for x in t: m=np.flatnonzero((abs(ST-x)<.03)&(s<.75)); o.append(SA[m[s[m].argmin()]]%360 if len(m) else np.nan)
    return np.array(o)
def direction(t,y,e,a,n=1000):
    k=np.isfinite(a); y,e,a=y[k],e[k],np.radians(a[k]); w=1/e; B=np.c_[np.ones(k.sum()),np.sin(a),np.cos(a),np.sin(2*a),np.cos(2*a)]
    def c(v): A=B*w[:,None]; z=v*w; return ((z-A@np.linalg.lstsq(A,z,rcond=None)[0])**2).sum()
    x=c(y); 
    def c2(j): A=(B[j])*w[:,None]; z=y*w; return ((z-A@np.linalg.lstsq(A,z,rcond=None)[0])**2).sum()   # angles shuffled, light and error stay together
    return int(k.sum()),round(float(x),1),'constant',round(float((((y-np.average(y,weights=w**2))*w)**2).sum()),1),'shuffles',sum(c2(rng.permutation(len(y)))<=x for _ in range(n))/n
def curve(d,i):
    k=d['source_id']==i; t,y,e=[np.asarray(d[c])[k].astype(float) for c in('g_obs_time','g_flux','g_flux_error')]; g=np.isfinite(t+y+e)&(e>0); t,y,e=t[g],y[g],e[g]; o=np.argsort(t); return t[o],y[o],e[o]
if __name__=='__main__':
    for w,ra,de in (('blue1',265.41682,-48.04886),('blue2',265.22358,-48.19010)):
        d=pickle.load(open(H/f'{w}_EpochPhotometry.pkl','rb')); t,f,e=curve(d,S[w]); m=np.median(f); y=f/m; s=e/m; print(f'\n{w}: {len(t)} measurements, G {25.80-2.5*np.log10(m):.2f} (zero point about), days {t[0]:.1f} to {t[-1]:.1f}; lowest {y.min():.3f}, highest {y.max():.3f}; three largest departures in errors',sorted([(round(float(a),1),round(float(b),3)) for a,b in zip((y-1)/s,y)],key=lambda x:-abs(x[0]))[:4])
        # equals
        sid=np.asarray(d['source_id']); F=np.asarray(d['g_flux']).astype(float); o=np.argsort(sid,kind='stable'); u,st=np.unique(sid[o],return_index=True); P=np.split(F[o],st[1:]); E_=np.split(np.asarray(d['g_flux_error']).astype(float)[o],st[1:]); r=[]
        def rob(v): v=v[np.isfinite(v)]; return (1.4826*np.median(abs(v-np.median(v)))/np.median(v),v.std()/np.median(v)) if len(v)>=30 else (np.nan,np.nan)
        for i,v,x in zip(u,P,E_):
            mm=np.nanmedian(v) if np.isfinite(v).any() else np.nan
            if mm>0 and abs(2.5*np.log10(mm/m))<.25: a=rob(v); g=np.isfinite(v+x); r.append((i,*a,(((v[g]-mm)/x[g])**2).mean() if g.sum()>=30 else np.nan))
        r=np.array([x[1:] for x in r if np.isfinite(x[1])]); me=(*rob(f),(((f-m)/e)**2).mean()); print(f'   scatter robust {me[0]:.4f}, full {me[1]:.4f}, per error {me[2]:.2f}; share of {len(r)} equally bright stars that scatter less:',[round(float((r[:,j]<me[j]).mean()),3) for j in range(3)],'median of equals',np.round(np.median(r,0),4))
        a=angle(t,ra,de); print('   direction of pass: n, chi2, share of shuffles as good:',direction(t,y,s,a))
        s2=np.hypot(s,.8*np.median(s)); fr=np.arange(.1,300,1/np.ptp(t)/3); p=gls(t,y,s2,fr)[:,0]; o=np.argsort(-p); top=[]
        for i in o:
            if all(abs(fr[i]-x)>.02 for x in top): top.append(fr[i])
            if len(top)==5: break
        Y=np.array([y[rng.permutation(len(y))] for _ in range(1000)]); mx=np.zeros(1000)
        for b in range(0,len(fr),40000): mx=np.maximum(mx,gls(t,None,s2,fr[b:b+40000],Y=Y).max(0))
        print('   frequencies',len(fr),'strongest periods (days)',[round(1/x,6) for x in top],'share explained',round(float(p.max()),3),'shuffles as strong',(mx>=p.max()).sum(),'of 1000; middle of shuffles',round(float(np.median(mx)),3))
        ok=abs(y-1)<4*1.4826*np.median(abs(y-1)); one=np.ones(ok.sum()); p1=gls(t[ok],y[ok],one,fr)[:,0]; Y=np.array([y[ok][rng.permutation(ok.sum())] for _ in range(1000)]); mx=np.zeros(1000)
        for b in range(0,len(fr),40000): mx=np.maximum(mx,gls(t[ok],None,one,fr[b:b+40000],Y=Y).max(0))
        print('   the same without weights (exact shuffle test):',round(1/fr[p1.argmax()],6),round(float(p1.max()),3),(mx>=p1.max()).sum(),'of 1000')
        x=2*np.pi*t*top[0]; A=np.c_[np.ones(len(t)),np.sin(x),np.cos(x)]/s2[:,None]; c=np.linalg.lstsq(A,y/s2,rcond=None)[0]; print('   its half swing',round(float(np.hypot(*c[1:])),4))
