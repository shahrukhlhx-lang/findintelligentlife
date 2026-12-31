# test of the models of blue-light.py on known stars: white dwarfs (parallax, catalogue temperature) and hot subdwarfs (spectra) that DECaPS measured without overexposure; and the two other blue stars of look 28
import runpy,pathlib,csv,glob,numpy as np; D=pathlib.Path(__file__).resolve(); A=runpy.run_path(str(D.with_name('blue-light.py'))); N=runpy.run_path(str(D.with_name('blue-net.py'))); viz=N['viz']; fit,B,R=A['fit'],A['B'],A['R']
def light(name):
    o=[]
    for p in glob.glob(str(R/f'known_{name}_*.csv')): o+=list(csv.DictReader(open(p)))
    return o
W=[x for _,x in viz('known_wd_plane2.tsv',{})]; S=[x for _,x in viz('known_sd_south.tsv',{})]
def match(cat,ra,de,L):
    o=[]
    for x in cat:
        q=[y for y in L if abs(float(y['ra'])-float(x[ra]))<.0007 and abs(float(y['dec'])-float(x[de]))<.0005 and all(np.isfinite(float(y['median_mag_'+b.lower()])) and int(y['nmag_ok_'+b.lower()])>0 for b in B)]
        if len(q)>=1: y=min(q,key=lambda y:float(y['median_mag_g'])); o.append((x,np.array([float(y['median_mag_'+b.lower()]) for b in B]),np.array([1.0857*float(y['err_'+b.lower()])/float(y['mean_'+b.lower()]) for b in B])))
    return o
P=match(W,'RA_ICRS','DE_ICRS',light('wd')); Q=match(S,'RAJ2000','DEJ2000',light('sd')); print(len(P),'white dwarfs and',len(Q),'hot subdwarfs with all five colours')
def test(P,k,Tn,name,dust):
    r=[];t=[];c2=[]
    for x,m,e in P:
        T0=float(x[Tn]) if x[Tn] else np.nan; E=dust(x); c,T,Eb,X,d=fit(m,np.hypot(e,.015),k,E+.005,E-.005); r.append(d); t.append(T/T0); c2.append(c); 
        if len(P)<8: print('   ',x.get('Name',x.get('GaiaEDR3')),x.get('SpClass'),m.round(2),'catalogue T',T0,'dust %.2f'%E,'our T %.0f chi2 %.1f'%(T,c),d.round(3))
    r=np.array(r); t=np.array(t); g=np.isfinite(t); print(f'{name} with {k}: rest scatter '+' '.join(f'{b} {1.4826*np.median(abs(r[:,i]-np.median(r[:,i]))):.3f} (middle {np.median(r[:,i]):+.3f})' for i,b in enumerate(B))+f'; T ours/catalogue: middle {np.median(t[g]):.2f}, within a quarter {np.mean(abs(t[g]-1)<.25):.0%} of {g.sum()}'); return t,r
dw=lambda x:round(min(float(x['meanAV'] or 0)/3.1,.295),2)
test(P,'white dwarf','TeffH','white dwarfs',dw); test(P,'black body','TeffH','white dwarfs',dw)
hot=[p for p in P if 14000<float(p[0]['TeffH'] or 0)<32000]; test(hot,'white dwarf','TeffH','white dwarfs 14,000 to 32,000 K',dw)
if Q: test(Q,'subdwarf','Teff','subdwarfs',lambda x:min(float(x['E(B-V)'] or .1),.29))
O=np.array([[*(m[:1]-m[1:2]),*(m[1:2]-m[2:3]),*(m[2:3]-m[3:4])] for _,m,_ in P])
for (ra,n) in ((265.12949,'first blue star'),(265.22359,'second blue star')):
    m=dict(zip((265.12949,265.22359),([16.8729,17.2563,17.55,17.7993,17.90],[18.7243,19.0521,19.34,19.5768,19.70])))[ra]
    for k in ('black body','white dwarf','subdwarf'): c,T,E,X,d=fit(np.array(m),np.full(5,.02),k,.19,.19); print(n,k,'full dust: T %.0f chi2 %.1f'%(T,c),d.round(3))
sd=[(float(x['Teff']),float(x['GMAG'])) for x in S if x['Teff'] and x['GMAG']]; sd=np.array(sd); print('known subdwarfs with T and M:',len(sd))
for a,b in ((15000,22000),(22000,26000),(26000,30000),(30000,38000),(38000,90000)): z=sd[(sd[:,0]>=a)&(sd[:,0]<b),1]; print(a,b,len(z),'M',np.percentile(z,[2.5,16,50,84,97.5]).round(1) if len(z)>2 else z)
