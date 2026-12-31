# step 3: colours of the star against models: black body, white dwarf (Koester, hydrogen, log g 8), hot subdwarf (Kurucz, log g 5), each through the DECam filters, dust E(B-V) 0 to the whole line of sight
import pathlib,re,csv,numpy as np; P=pathlib.Path(__file__).resolve().parents[2]; R=P/'data/candidates/blue/raw'; S=P/'data/random/follow-up/raw/svo'; B='grizY'
F={b:np.loadtxt(R/f'filt/{b}.txt') for b in B}
def ext(w): # Cardelli 1989, R 3.1, w in nm
    y=1000/w; x=y-1.82; a=1+.17699*x-.50447*x**2-.02427*x**3+.72085*x**4+.01979*x**5-.77530*x**6+.32999*x**7; b=1.41338*x+2.28305*x**2+1.07233*x**3-5.38434*x**4-.62251*x**5+5.30260*x**6-2.09002*x**7; r=3.1*a+b; i=y<1.1; r[i]=3.1*.574*y[i]**1.61-.527*y[i]**1.61; return r
def mags(l,f,E): # l in A, f per A; AB
    o=[]
    for b in B:
        w,t=F[b].T; g=np.interp(w,l,f)*10**(-.4*E*.86*ext(w/10)); o.append(-2.5*np.log10(np.trapezoid(g*t*w,w)/np.trapezoid(t/w,w))) # 0.86: Schlafly & Finkbeiner 2011 scale
    return np.array(o)
def rows(m): 
    t=(S/f'{m}.xml').read_text(errors='replace'); return [[re.sub(r'<!\[CDATA\[|\]\]>','',x).strip() for x in re.findall(r'<TD>(.*?)</TD>',r,re.S)] for r in re.findall(r'<TR>(.*?)</TR>',t,re.S)]
def spec(m,i):
    p=S/f'{m}_{i}.xml'
    if not p.exists(): return None
    a=np.array([[float(x) for x in re.findall(r'<TD>([^<]*)</TD>',r)[:2]] for r in re.findall(r'<TR>(.*?)</TR>',p.read_text(errors='replace'),re.S)]); return a.T
M={'black body':[],'white dwarf':[],'subdwarf':[]}; l=np.arange(3500,11000,5.)
for T in (9000,10000,12000,14000,17000,20000,25000,30000,35000,40000,50000,60000,80000,120000): M['black body'].append((T,l,l**-5./(np.exp(1.4388e8/l/T)-1)))
for c in rows('koester2'):
    i=re.search(r'fid=(\d+)',' '.join(c)); 
    if c[1]=='8' and i and (z:=spec('koester2',i[1])) is not None: M['white dwarf'].append((int(c[0]),*z))
for c in rows('Kurucz2003'):
    s=' '.join(c); m=re.search(r'teff:(\d+), logg:5, meta:0(?:\.0)?,',s); i=re.search(r'fid=(\d+)',s)
    if m and i and (z:=spec('Kurucz2003',i[1])) is not None: M['subdwarf'].append((int(m[1]),*z))
EE=np.arange(0,.301,.01); TT=np.exp(np.linspace(np.log(9000),np.log(120000),160)); G={}
for k,v in M.items():
    v.sort(key=lambda x:x[0]); t=[x[0] for x in v]; g=np.array([[mags(x[1],x[2],e) for e in EE] for x in v]); g=g-g[...,:1]; G[k]=(np.array([T for T in TT if t[0]<=T<=t[-1]]),t,g)
def grid(k): T,t,g=G[k]; return T,np.array([[[np.interp(np.log(q),np.log(t),g[:,e,b]) for b in range(5)] for e in range(len(EE))] for q in T])
GR={k:grid(k) for k in G}
def fit(m,err,k,emax=.19,emin=0.): # m: 5 magnitudes; free scale; returns best chi2, T, E and all chi2
    T,g=GR[k]; w=1/err**2; d=m-g; c=(d*w).sum(-1)/w.sum(); x=(((d-c[...,None])**2)*w).sum(-1); x[:,(EE>emax+.001)|(EE<emin-.001)]=np.inf; i=np.unravel_index(x.argmin(),x.shape); return x[i],T[i[0]],EE[i[1]],x,m-g[i]-c[i]
if __name__=='__main__':
    s=min(csv.DictReader(open(R/'decaps_near.csv')),key=lambda x:abs(float(x['ra'])-265.41683)+abs(float(x['dec'])+48.04885)); m=np.array([float(s['median_mag_'+b.lower()]) for b in B]); fl=np.array([float(s['mean_'+b.lower()]) for b in B]); er=1.0857*np.array([float(s['err_'+b.lower()]) for b in B])/fl; print('star',m,'statistical errors',er.round(4)); err=np.hypot(er,.015)
    for k in GR:
        for a,b in ((0,.19),(0,0),(.09,.09),(.19,.19)):
            x,T,E,X,r=fit(m,err,k,b,a); ok=(X<x+4).any(1); print(f'{k:12s} dust {a}-{b}: chi2 {x:.1f} (3 free), T {T:.0f} (95%: {GR[k][0][ok].min():.0f} to {GR[k][0][ok].max():.0f}), dust {E:.2f}, rest '+' '.join(f'{v:+.3f}' for v in r))
