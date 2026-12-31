# R3: one red dwarf, or a red dwarf with a white dwarf. Red dwarf = line of the bright red stars of the field in g-i, r-i against i-z, scatter as measured. White dwarf = Montreal tables (hydrogen, SDSS g r i z; file loaded today by the work on the blue star).
# Data: g r i z of DR10 with a floor of 0.03 mag, parallax of Gaia DR4 with -0.037 zero point. Free: red dwarf 2 (i-z, light), white dwarf +2 (temperature, surface gravity), distance held by the parallax.
import runpy,pathlib,numpy as np,csv,io,contextlib
D=pathlib.Path(__file__).resolve().parent; b_=io.StringIO()
with contextlib.redirect_stdout(b_): Q=runpy.run_path(str(D/'red-real.py'),run_name='x')
cg,sg,cr,sr=[Q[k] for k in('cg','sg','cr','sr')]; ROOT=Q['ROOT']; T=[l.split() for l in open(ROOT/'data/candidates/blue/raw/mont/Table_DA.txt').read().splitlines()[2:] if l.strip()]; W=np.array([[float(x) for x in l[:43]] for l in T if len(l)>42]); W=W[(W[:,0]>=5000)]
fl=lambda m:10**(.4*(22.5-m)); obs=np.array([20.631742,19.737392,18.450197,17.869766]); par,ep=1.7776+.0374,.198
def model(q,F,w=None,d=None,A=(.13,.09,.07,.05)): # F = light in i
    m=fl(np.array([-2.5*np.log10(F)+22.5+np.polyval(cg,q),-2.5*np.log10(F)+22.5+np.polyval(cr,q),-2.5*np.log10(F)+22.5,-2.5*np.log10(F)+22.5-q])); wd=0
    if w is not None: wd=fl(w[[26,27,28,29]]+5*np.log10(d/10)+np.array(A))
    return m,wd
def chi(q,F,w=None,d=None,A=(.13,.09,.07,.05)):
    m,wd=model(q,F,w,d,A); t=m+wd; s=np.hypot(.03*np.log(10)/2.5*t,np.array([sg,sr,0,0])*np.log(10)/2.5*m); return (((fl(obs)-t)/s)**2).sum()
from scipy.optimize import minimize
def best(w=None,A=(.13,.09,.07,.05)):
    f=lambda p:chi(p[0],np.exp(p[1]),w,1000/p[2] if w is not None else None,A)+(((p[2]-par)/ep)**2 if w is not None else 0)+(1e3 if not .2<p[0]<1.1 or (w is not None and p[2]<.3) else 0)
    return min((minimize(f,[q0,np.log(fl(obs[2])),par],method='Nelder-Mead',options=dict(xatol=1e-4,fatol=1e-3,maxiter=2000)) for q0 in(.5,.62)),key=lambda r:r.fun)
if __name__=='__main__':
    r=best(); print('one red dwarf: chi2 %.1f for 4 numbers, 2 free; BIC %.1f; i-z %.2f'%(r.fun,r.fun+2*np.log(4),r.x[0]))
    for A in((0,0,0,0),(.13,.09,.07,.05),(.26,.18,.14,.1)):
        R=[(best(w,A),w) for w in W if w[0]<=60000]; c=np.array([x[0].fun for x in R]); j=c.argmin(); x,w=R[j]; k=c<c.min()+2.3; w1=np.array([u[1] for u in R])
        print('with a white dwarf, dust A_g %.2f: chi2 %.2f for 5 numbers, 5 free; BIC %.1f; best T %.0f logg %.1f mass %.2f, parallax %.2f, M_g %.2f, i-z %.2f; within 68%%: T %.0f-%.0f, mass %.2f-%.2f'%(A[0],x.fun,x.fun+5*np.log(5),w[0],w[1],w[2],x.x[2],w[26],x.x[0],w1[k,0].min(),w1[k,0].max(),w1[k,2].min(),w1[k,2].max()))
        for lg in(7.5,8,8.5): u=[(c[i],w1[i,0]) for i in range(len(c)) if w1[i,1]==lg]; m=min(u); print('   logg %.1f: best T %.0f chi2 %.1f; T allowed (chi2 < +4 of best) %s'%(lg,m[1],m[0],[int(t) for v,t in u if v<c.min()+4]))
        if A[0]==.13:
            m,wd=model(x.x[0],np.exp(x.x[1]),w,1000/x.x[2],A); print('   share of the white dwarf in g r i z',(wd/(m+wd)).round(3)); u=w; print('   expected magnitudes of the white dwarf: FUV %.1f NUV %.1f u %.1f g %.1f'%tuple(u[[41,42,25,26]]+5*np.log10(1000/x.x[2]/10)))
    A=(.13,.09,.07,.05); G=[(best(w,A),w) for w in W if w[1]==8 and w[0]<=20000]; x,w=min(G,key=lambda t:t[0].fun); m,wd=model(x.x[0],np.exp(x.x[1]),w,1000/x.x[2],A); print('gravity fixed at 8.0 (added afterwards): chi2 %.2f for 5 numbers, 4 free; T %.0f, M_g %.2f, parallax %.2f, share in g r i z'%(x.fun,w[0],w[26],x.x[2]),(wd/(m+wd)).round(2),'FUV %.1f NUV %.1f'%tuple(w[[41,42]]+5*np.log10(100/x.x[2])))
