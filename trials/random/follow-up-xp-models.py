# are the lines of a white dwarf or of a hot subdwarf in Gaia's small spectra? Models (Spanish Virtual Observatory) turned into Gaia coefficients by GaiaXPy's own simulator, dust E(B-V) 0 to 0.2 free, scale free.
# White dwarf: Koester hydrogen models, log g 8. Hot subdwarf: Kurucz, log g 5 (real ones 5 to 6). Run with the environment that has GaiaXPy.
import runpy,pathlib,re,numpy as np,pandas as pd,pickle
from gaiaxpy import simulate
N=runpy.run_path(str(pathlib.Path(__file__).with_name('follow-up-net.py'))); get=N['get']; H=N['H']; U='https://svo2.cab.inta-csic.es/theory/newov2/ssap.php'
def tab(m):
    t=get(U,f'svo/{m}.xml',dict(model=m)).decode(); o=[]
    for r in re.findall(r'<TR>(.*?)</TR>',t,re.S): c=[re.sub(r'<!\[CDATA\[|\]\]>','',x).strip() for x in re.findall(r'<TD>(.*?)</TD>',r,re.S)]; o.append(c)
    return o
def spec(m,fid):
    t=get(U,f'svo/{m}_{fid}.xml',dict(model=m,fid=fid)).decode(); a=np.array([[float(x) for x in re.findall(r'<TD>([^<]*)</TD>',r)[:2]] for r in re.findall(r'<TR>(.*?)</TR>',t,re.S)]); return a[:,0]/10,a[:,1]
w=np.arange(300,1100,1.)
def ext(w): # Cardelli 1989, R 3.1, optical part, A(lambda)/E(B-V)
    x=1000/w-1.82; a=1+.17699*x-.50447*x**2-.02427*x**3+.72085*x**4+.01979*x**5-.77530*x**6+.32999*x**7; b=1.41338*x+2.28305*x**2+1.07233*x**3-5.38434*x**4-.62251*x**5+5.30260*x**6-2.09002*x**7; y=1000/w; ir=y<1.1; r=3.1*a+b; r[ir]=3.1*.574*y[ir]**1.61-.527*y[ir]**1.61; return r
rows=[]; info=[]
for c in tab('koester2'):
    if c[1] in('6.5','7','8') and c[0] in('9000','10000','12000','14000','17000','20000','25000','30000','40000','60000','80000'): info.append(('WD log g '+c[1],int(c[0]),*spec('koester2',re.search(r'fid=(\d+)',c[-1] if 'fid' in c[-1] else ' '.join(c))[1])))
K=tab('Kurucz2003')
for c in K:
    s=' '.join(c); m=re.search(r'teff:(\d+), logg:5, meta:0(?:\.0)?,',s)
    if m and int(m[1]) in(9000,10000,12000,14000,17000,20000,25000,28000,30000,35000,40000,45000,50000): info.append(('log g 5',int(m[1]),*spec('Kurucz2003',re.search(r'fid=(\d+)',s)[1])))
print([(a,b) for a,b,*_ in info])
L=[]
for a,b,l,f in info:
    s=np.array([np.trapezoid(np.interp(np.linspace(x-.5,x+.5,9),l,f),dx=.125) for x in w]); s/=np.interp(550,w,s)
    for E in (0,.05,.1,.15,.2): rows.append(dict(source_id=len(rows)+1,flux=s*10**(-.4*E*ext(w))*1e-19)); L.append((a,b,E))
o=simulate(pd.DataFrame(rows),sampling=w,save_file=False,disable_info=True)[0]; M={b:np.stack(o[f'{b}_coefficients'].to_numpy()) for b in('bp','rp')}; print({b:x.shape for b,x in M.items()})
pickle.dump((L,M),open(H/'xp_models.pkl','wb'))
R=pickle.load(open(H/'xp_rows.pkl','rb')); nm=list(pd.read_pickle(H/'xp_calibrated.pkl')['name']); X=[np.r_[r['bp_coefficients'],r['rp_coefficients']] for r in R]; E_=[np.r_[r['bp_coefficient_errors'],r['rp_coefficient_errors']] for r in R]; MM=np.c_[M['bp'],M['rp']]; fl=.01
def chi(d,e,m): e=np.hypot(e,fl*np.r_[np.full(51,abs(d[0])),np.full(55,abs(d[51]))]); k=(m/e)@(d/e)/((m/e)**2).sum(); return (((d-k*m)/e)**2).sum()
T=['WD log g 8','WD log g 7','WD log g 6.5','log g 5']; tt=sorted({l[1] for l in L}); print('chi square for 106 numbers, best dust 0 to 0.2 (with 1% added error); rows: temperature; columns:',T)
for n,d,e in zip(nm,X,E_):
    if n.startswith('look'): continue
    c=np.array([chi(d,e,m) for m in MM]); print('\n',n,'best of each',{t:(lambda j:(round(float(c[j]),1),L[j][1],L[j][2]))(min((i for i,l in enumerate(L) if l[0]==t),key=lambda i:c[i])) for t in T})
    if n[:4]!='blue': continue
    for q in tt:
        v=[min([c[i] for i,l in enumerate(L) if l[0]==t and l[1]==q],default=np.nan) for t in T]; w_=[min([c[i] for i,l in enumerate(L) if l[0]==t and l[1]==q and .1<=l[2]<=.2],default=np.nan) for t in T]; print('  ',q,np.round(v,0),'with dust 0.1 to 0.2:',np.round(w_,0))
print('\nmeasured stars as patterns (chi square, 106 numbers)')
for a in range(len(nm)):
    if nm[a][:5] not in('blue1','blue2'): continue
    print(nm[a],{nm[b]:round(float(chi(X[a],np.hypot(E_[a],E_[b]*X[a][0]/X[b][0]),X[b])),1) for b in range(len(nm)) if b!=a and nm[b]!='look9'})
