# step 4 and way B: for each kind a true brightness, a density along the line of sight, speeds of each population; with parallax, brightness and motion: distance, speed, height, and the expected number of such stars. No sampling: grids in distance and Monte Carlo in velocity.
import numpy as np,sys; rng=np.random.default_rng(28)
l,b=np.radians(343.18495),np.radians(-9.25240); G0=19.7146; PX,PE,ZP=-.2663,.2870,-.0285; pml,pmb=-13.0637,.2613; EPM=.20 # DR4, motion along l and b is set below from ra, dec
from astropy.coordinates import SkyCoord; import astropy.units as u
q=SkyCoord(265.41682*u.deg,-48.048857*u.deg,pm_ra_cosdec=-6.9095*u.mas/u.yr,pm_dec=-11.0902*u.mas/u.yr).galactic; pml,pmb=q.pm_l_cosb.value,q.pm_b.value
R0,Z0=8.122,.0208; VS=np.array([12.9,245.6,7.78]) # position and motion of the Sun as in Roche 2024 (x to the centre, y with the rotation, z north)
er=np.array([np.cos(b)*np.cos(l),np.cos(b)*np.sin(l),np.sin(b)]); el=np.array([-np.sin(l),np.cos(l),0]); eb=np.array([-np.sin(b)*np.cos(l),-np.sin(b)*np.sin(l),np.cos(b)])
D=np.arange(.05,45,.01); X=-R0+D*er[0]; Y=D*er[1]; Z=Z0+D*er[2]; R=np.hypot(X,Y); r=np.sqrt(R*R+Z*Z)
EBV=.186*(1-np.exp(-D*abs(er[2])/.12)); AG=2.95*EBV # dust in a layer of 120 pc; all of it is 0.186
# escape speed: potential of Roche 2024 (their table 2 and best NFW halo 0.55e12, c 13.9), to twice R200; heavier: halo 1.1e12
Gn=4.30092e-6
def phi(R_,z,M200,c):
    p=-Gn*1.067e10/np.sqrt(R_**2+z**2+.3**2)-Gn*3.944e10/np.sqrt(R_**2+(5.3+np.sqrt(z**2+.25**2))**2)-Gn*3.944e10/np.sqrt(R_**2+(2.6+np.sqrt(z**2+.8**2))**2); rc=3*.07**2/8/np.pi/Gn; r2=(M200/(4/3*np.pi*200*rc))**(1/3); rs=r2/c; s=np.sqrt(R_**2+z**2); return p-Gn*M200/(np.log(1+c)-c/(1+c))*np.log(1+s/rs)/s,r2
def vesc(R_,z,M=.55e12,c=13.9): a,r2=phi(R_,z,M,c); return np.sqrt(2*abs(a-phi(2*r2,0,M,c)[0]))
VE,VH=vesc(R,Z),vesc(R,Z,1.1e12,13.)
# populations: density relative to the one at the Sun, rotation, spreads (R, phi, z) in km/s
def expd(hr,hz,flat): return np.exp(-(R-R0)/hr)*(1/np.cosh(Z/(2*hz))**2)/(1/np.cosh(Z0/(2*hz))**2) if not flat else np.exp(-(R-R0)/hr-(abs(Z)-Z0)/hz)
hal=lambda n,q:(np.sqrt(R0**2)/np.sqrt(R*R+(Z/q)**2+.5**2))**n
xb=X*np.cos(np.radians(27))+Y*np.sin(np.radians(27)); yb=-X*np.sin(np.radians(27))+Y*np.cos(np.radians(27)); bul=np.exp(-(np.sqrt((xb/.7)**2+(yb/.44)**2+(Z/.4)**2))) # bar-shaped bulge, middle value 1
POP={'thin disc':(expd(2.6,.30,0),215,(40,28,22)),'thick disc':(expd(2.0,.9,1),180,(65,50,45)),'halo':(hal(2.8,.7),0,(140,95,95)),'bulge':(bul,None,(115,115,100))}
def velprob(n,vf=1.,nv=20000): # chance density of the measured motion at each distance, per (mas/yr)^2, and the transverse speeds
    _,vr,sg=POP[n]; sg=np.array(sg)*vf; o=np.zeros(len(D)); ct,sn=-X/np.maximum(R,.01),Y/np.maximum(R,.01) # Galactic angle: direction of rotation at the place
    for i,d in enumerate(D):
        # unit vectors: outward (X/R,Y/R), rotation: at the Sun (0,1); general (Y/R,-X/R)
        eR=np.array([X[i],Y[i],0])/max(R[i],.01); eT=np.array([Y[i],-X[i],0])/max(R[i],.01); v0=(vr if vr is not None else min(75*R[i],180)); m=v0*eT-VS; C=sg[0]**2*np.outer(eR,eR)+sg[1]**2*np.outer(eT,eT)+sg[2]**2*np.outer([0,0,1],[0,0,1]); A=np.array([el,eb]); mu=A@m/(4.74*d); S=A@C@A.T/(4.74*d)**2+np.eye(2)*EPM**2; z=np.array([pml,pmb])-mu; o[i]=np.exp(-.5*z@np.linalg.solve(S,z))/(2*np.pi*np.sqrt(np.linalg.det(S)))
    return o
W=D[None,:]; plx=lambda pe:np.exp(-.5*((PX-ZP-1/D)/(PE*pe))**2)/(np.sqrt(2*np.pi)*PE*pe)
# kinds: true brightness (middle, spread) lists and density at the Sun per cubic parsec for thin, thick, halo; bulge set by ratio
KIND={'white dwarf':dict(M=None),'light or young white dwarf':dict(M=[(7.,.8,1.)]),'hot subdwarf':dict(M=[(4.6,.8,.85),(5.8,.8,.15)]),'ordinary hot star or hot giant':dict(M=[(.8,1.0,1.)])}
def lum(k,sh=0,wd=1.):
    m=G0-5*np.log10(D*100)-AG; return sum(w*np.exp(-.5*((m-(a+sh))/(s*wd))**2)/(s*wd)/np.sqrt(2*np.pi) for a,s,w in KIND[k]['M'])
def post(w): c=np.cumsum(w); c/=c[-1]; return [float(np.interp(x,c,D)) for x in(.5,.16,.84,.025,.975)]
VT=4.74*D*np.hypot(pml,pmb); VL=4.74*D*pml+VS@el; VB=4.74*D*pmb+VS@eb; VG=np.hypot(VL,VB) # across the sky, seen from the Sun; and with the Sun's own motion taken out
def table(w,name):
    d=post(w); f=lambda V:[(lambda s,c:(float(np.interp(.5,c,s)),float(np.interp(.16,c,s)),float(np.interp(.84,c,s)),float(np.interp(.025,c,s)),float(np.interp(.975,c,s))))(np.sort(V),(lambda q:np.cumsum(q)/q.sum())(w[np.argsort(V)]))][0]
    fm=lambda t,n=0:f'{t[0]:.{n}f} (68%: {t[1]:.{n}f} to {t[2]:.{n}f}; 95%: {t[3]:.{n}f} to {t[4]:.{n}f})'; p=w/w.sum(); print(f'  {name}: distance {fm(d,1)} kpc; seen from the Sun {fm(f(VT))} km/s; Sun taken out {fm(f(VG))} km/s; height {fm(f(Z),2)} kpc; chance above escape speed {(p*(VG>VE)).sum():.4f} (light halo), {(p*(VG>VH)).sum():.4f} (heavy)')
if __name__=='__main__':
    print('motion along l and b',round(pml,2),round(pmb,2),'| a star at rest in the Milky Way would show this motion along l at',round(float(-(VS@el)/4.74/pml),2),'kpc'); print('   d  height  R   from the Sun  Sun taken out  escape(light) escape(heavy) M_G')
    for d in(.5,1,2,3,4,5,6,8,10,12,15,20): i=np.argmin(abs(D-d)); print(f'{d:5} {Z[i]:6.2f} {R[i]:5.1f} {VT[i]:8.0f} {VG[i]:12.0f} {VE[i]:12.0f} {VH[i]:12.0f}   {G0-5*np.log10(D[i]*100)-AG[i]:.2f}')
    print('escape speed at the Sun',vesc(R0,Z0).round(),vesc(R0,Z0,1.1e12,13).round())
