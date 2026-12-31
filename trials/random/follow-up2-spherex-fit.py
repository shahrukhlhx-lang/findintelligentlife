# B: is it a smooth rise, a hump of starlight, or lines? Fits to the single measurements of the thing of look 15; the same search at the 30 empty places; a hump put in by hand
import runpy,pathlib,numpy as np; Q=pathlib.Path(__file__).parent; Z=runpy.run_path(str(Q/'follow-up2-spherex-sum.py'),run_name='x'); a,E_,N,H=Z['a'],Z['E_'],Z['N'],Z['H']
t=N['get']('https://raw.githubusercontent.com/lephare-photoz/lephare-data/main/sed/GAL/COSMOS_SED/Ell5_A_0.sed','ell5.sed').decode().splitlines(); T=np.array([[float(x) for x in l.split()[:2]] for l in t if l and l[0]!='#']); tl,tf=T[:,0]/1e4,T[:,1]*T[:,0]**2; tf/=np.interp(1.6,tl,tf) # F_nu, 1 at 1.6 micrometres
def data(n,lo=.75):
    m=(a['n']==n)&(a['lam']>lo); l,f,e=a['lam'][m],a['f'][m],np.hypot(E_[m],0); 
    for _ in range(3): # single values more than 4 errors from a running middle are left out
        r=np.array([np.median(f[abs(np.log(l/x))<.06]) for x in l]); g=abs(f-r)<4*np.hypot(e,.1*abs(r)); 
        if g.all(): break
        l,f,e=l[g],f[g],e[g]
    return l,f,e
AL=np.arange(-1,6.01,.1); ZS=np.arange(.3,2.501,.02)
def lsq(A,f,e): # non-negative light only
    from scipy.optimize import nnls; c,r=nnls(A/e[:,None],f/e); return r*r,c
def pl(l,f,e): return min((((((f-k*p)/e)**2).sum(),x,k) for x in AL for p in[(l/3.4)**x] for k in[max(0,(f*p/e**2).sum()/(p*p/e**2).sum())]))
def both(l,f,e,zs=ZS,al=AL[::5]): 
    b=(np.inf,)
    for z in zs:
        s=np.interp(l/(1+z),tl,tf)
        for x in al:
            r,c=lsq(np.c_[s,(l/3.4)**x],f,e); b=min(b,(r,z,x,c[0],c[1]),key=lambda u:u[0])
    return b
def lines(l,f,e,m,dl): # one extra step at one wavelength (width = one step of the camera)
    o=[]
    for x in np.arange(.8,4.95,.01):
        w=np.exp(-.5*((l-x)/np.maximum(dl/2.355,.004))**2); s=(w*w/e**2).sum(); 
        if (w>.5).sum()<2: continue
        o.append((((f-m)*w/e**2).sum()/s**.5,x,((f-m)*w/e**2).sum()/s))
    return sorted(o,key=lambda u:-u[0])
def dlam(n,l): return np.interp(l,np.sort(a['lam']),a['dl'][np.argsort(a['lam'])])
if __name__=='__main__':
    print('pattern of starlight: 5e9 year old elliptical; hump at',tl[(tl>1)&(tl<3)][np.argmax(tf[(tl>1)&(tl<3)])])
    for n in('ours','quasar'):
        l,f,e=data(n); p=pl(l,f,e); b=both(l,f,e); print('\n',n,len(l),'measurements; power law chi2 %.1f power %.1f'%p[:2],'| starlight + power law chi2 %.1f redshift %.2f power %.1f starlight at hump %.0f, power law at 3.4 %.0f'%b,'| better by %.1f'%(p[0]-b[0])); g=[x for x in AL if (((f-(q:=(l/3.4)**x)*(f*q/e**2).sum()/(q*q/e**2).sum())/e)**2).sum()<p[0]+1]; print('   power, 1 error:',min(g).round(1),max(g).round(1)); l2,f2,e2=data(n,2.); p2=pl(l2,f2,e2); g=[x for x in AL if (((f2-(q:=(l2/3.4)**x)*(f2*q/e2**2).sum()/(q*q/e2**2).sum())/e2)**2).sum()<p2[0]+1]; print('   2 to 5 micrometres only: %d values, chi2 %.1f, power %.1f'%(len(l2),*p2[:2]),min(g).round(1),max(g).round(1))
        zz=[(z,both(l,f,e,[z])[0]) for z in np.arange(.3,2.51,.1)]; print('   chi2 with redshift',[(round(z,1),round(c-b[0],1)) for z,c in zz])
        m=b[3]*np.interp(l/(1+b[1]),tl,tf)+b[4]*(l/3.4)**b[2]; q=lines(l,f,e,m,dlam(n,l)); s=[]; 
        for u in q:
            if all(abs(u[1]-v[1])>.05*u[1] for v in s): s.append(u)
            if len(s)==4: break
        print('   strongest single steps above the smooth curve (errors, micrometres, microjansky):',[tuple(np.round(u,2)) for u in s])
    mx=[]
    for i in range(30):
        l,f,e=data('empty%d'%i); q=lines(l,f,e,np.zeros(len(l)),dlam('',l)); mx.append(q[0][0])
    print('\nstrongest step at the 30 empty places:',np.sort(mx)[-5:].round(1))
    # a hump put in by hand: half of the light at 3.4 micrometres from stars, at redshift 0.8, 1.06, 1.4; noise of our measurements
    l,f,e=data('ours'); rng=np.random.default_rng(5); p2=1.8; tot=172.
    for z in(.8,1.06,1.4):
        s=np.interp(l/(1+z),tl,tf)/np.interp(3.4/(1+z),tl,tf); k=0; zz=[]
        for _ in range(40):
            y=tot*(.5*s+.5*(l/3.4)**p2)+e*rng.standard_normal(len(l)); b=both(l,y,e,ZS[::3]); d=pl(l,y,e)[0]-b[0]; k+=d>=16; zz.append(b[1])
        print('put in at redshift',z,': found',k,'of 40; redshift found',np.quantile(zz,[.16,.5,.84]).round(2))
    k=0
    for _ in range(40): y=tot*(l/3.4)**p2+e*rng.standard_normal(len(l)); k+=pl(l,y,e)[0]-both(l,y,e,ZS[::3])[0]>=16
    print('no hump put in: falsely found',k,'of 40')
