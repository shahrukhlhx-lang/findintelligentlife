# (a) known pairs of white dwarf and red dwarf with a spectrum (SDSS list of 2016, 978 rows): would our rule find them, and do the three stars lie among them? SDSS colours are close to, not equal to, those of DECam.
# (b) how often a random empty place of the deepest green exposure holds as much light as R1 and R2 have too much (blend by chance)
import runpy,pathlib,numpy as np,io,contextlib,pickle; D=pathlib.Path(__file__).resolve().parent; X=runpy.run_path(str(D/'red-net.py'))
with contextlib.redirect_stdout(io.StringIO()): Q=runpy.run_path(str(D/'red-real.py'),run_name='x')
a=X['viz']('wdms_known.tsv',[]); K=np.array([[float(m.get(c+'mag') or 'nan') for c in 'ugriz'] for _,m in a]); cg=Q['cg']; k=np.isfinite(K).all(1)&(K[:,1]<21.5)&(K[:,4]<20.5); iz=K[:,3]-K[:,4]; gi=K[:,1]-K[:,3]; d=np.polyval(cg,iz)-gi; w=k&(iz>.45)&(iz<.95)
print('known pairs good',k.sum(),'with i-z 0.45-0.95',w.sum(),'of these more than 0.3 mag too green: %.2f, more than 0.5: %.2f; middle %.2f mag'%((d[w]>.3).mean(),(d[w]>.5).mean(),np.median(d[w])))
C=np.c_[K[:,1]-K[:,2],K[:,2]-K[:,3],iz]
for n,c in (('R1',(.72,1.83,.70)),('R2',(.66,1.51,.79)),('R3',(.89,1.29,.58)),('296.63567',(.64,1.01,.47))): h=np.sqrt(((C[k]-c)**2).sum(1)); print(n,'known pairs within 0.2 mag in colour space:',(h<.2).sum(),'nearest %.2f'%h.min())
v=np.array(pickle.load(open(X['H']/'empty.pkl','rb'))[('g',754808)]); f=v[:,1]; m=np.median(f); s=1.4826*np.median(abs(f-m)); print('random places',len(f),'scatter %.4f'%s,'| at least 0.098 (R1) %.4f | at least 0.177 (R2) %.4f | as far below zero %.4f %.4f'%tuple(np.mean(q) for q in(f-m>=.098,f-m>=.177,f-m<=-.098,f-m<=-.177)))
