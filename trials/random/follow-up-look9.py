# red star of look 9: DR4 line, neighbours in space and motion within 4 degrees (Gaia DR3 at IRSA), chance measured with the same box moved in motion; TESS with sky taken away; H-alpha and size
import runpy,pathlib,csv,io,numpy as np; N=runpy.run_path(str(pathlib.Path(__file__).with_name('follow-up-net.py'))); tap=N['tap']; H=N['H']
I=220278465909473408; R0,D0=59.58384,36.83328
a=tap(N['ESA'],'look9_dr4.csv',f"SELECT * FROM gaiadr4.gaia_source WHERE source_id={I}",tries=4)
if a: s=list(csv.DictReader(io.StringIO(a)))[0]; print({k:s[k][:10] for k in s if k in('parallax','parallax_error','pmra','pmra_error','pmdec','pmdec_error','ruwe','phot_g_mean_mag','bp_rp','astrometric_excess_noise','ipd_frac_multi_peak','ipd_gof_harmonic_amplitude','ag_gspphot','radial_velocity')})
P,X,Y=(float(s['parallax']),float(s['pmra']),float(s['pmdec'])) if a else (3.46,4.34,-7.01)
b=tap(N['IRSA'],'look9_near.csv',f"SELECT source_id,ra,dec,parallax,parallax_error,pmra,pmdec,phot_g_mean_mag,bp_rp,ruwe FROM gaia_dr3_source WHERE CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{R0},{D0},4))=1 AND parallax BETWEEN 3.05 AND 3.9 AND parallax_error<0.15 AND pmra BETWEEN -8 AND 17 AND pmdec BETWEEN -20 AND 6 AND ruwe<1.4 AND bp_rp BETWEEN 0.5 AND 4",timeout=170)
L=list(csv.DictReader(io.StringIO(b))) if b else []; g=lambda k:np.array([float(r[k] or 'nan') for r in L]); ra,de,pl,pe,x,y,G,C=[g(k) for k in('ra','dec','parallax','parallax_error','pmra','pmdec','phot_g_mean_mag','bp_rp')]; M=G+5*np.log10(pl/100); print(len(L),'stars within 4 degrees at 256 to 328 parsec')
k=C>2; o=np.argsort(C[k]); med=lambda c:np.array([np.median(M[k][abs(C[k]-v)<.12]) if (abs(C[k]-v)<.12).sum()>8 else np.nan for v in c]); red=k&(M<med(C)-.75); print('red stars',k.sum(),'of these more than 0.75 mag too bright',red.sum())
print('own: true brightness',18.214+5*np.log10(P/100),'middle at its colour',med([3.462]),'stars there',(abs(C-3.462)<.12).sum())
for rad in (1,2): 
    n=lambda q,dx=0,dy=0:int((q&(np.hypot(x-X-dx,y-Y-dy)<rad)).sum())
    c=[(n(k,dx,dy),n(red,dx,dy)) for dx,dy in [(4,0),(-4,0),(0,4),(0,-4),(3,3),(-3,3),(3,-3),(-3,-3)]]; print(f'within {rad} mas a year of its motion: red stars',n(k),', too bright',n(red),'; same circle moved by 4 mas:',c)
q=red&(np.hypot(x-X,y-Y)<2); [print('   ',L[i]['source_id'],round(ra[i],2),round(de[i],2),'plx',round(pl[i],2),'pm',round(x[i],1),round(y[i],1),'G',round(G[i],2),'colour',round(C[i],2),'too bright by',round(float(med([C[i]])[0]-M[i]),2)) for i in np.flatnonzero(q)[:30]]
# TESS
from astropy.io import fits; from astropy.timeseries import LombScargle; import zipfile
z=zipfile.ZipFile(H/'raw/tess_look9_s59.zip'); T=fits.open(io.BytesIO(z.read(z.namelist()[0])))[1].data; g_=(T['QUALITY']==0); t=T['TIME'][g_]; F=T['FLUX'][g_].astype(float); E=F.copy(); m=np.ones((5,5),bool); m[1:4,1:4]=False; bg=np.median(F[:,m],1)
def lc(v): 
    v=v-bg; n=18; w=len(v)//n*n; a=t[:w].reshape(-1,n).mean(1); q=np.median(v[:w].reshape(-1,n),1); r=q-np.array([np.median(q[abs(a-u)<.75]) for u in a]); ok=abs(r)<4*1.4826*np.median(abs(r)); return a[ok],r[ok],np.median(q)
f=np.linspace(1/1.5,12,30000); rng=np.random.default_rng(9); res={}
for i in range(1,4):
    for j in range(1,4):
        a_,r_,md=lc(F[:,i,j]); p=LombScargle(a_,r_).power(f); res[i,j]=(round(1/f[p.argmax()],4),round(float(p.max()),3),round(float(md),1),round(float(r_.std()),2))
print('TESS, periods 0.08 to 1.5 days: pixel (row, column): period, strength, light above sky, scatter'); [print('  ',k_,v) for k_,v in res.items()]
a_,r_,md=lc(F[:,2,2]); p=LombScargle(a_,r_).power(f).max(); print('   middle pixel, shuffles as strong',sum(LombScargle(a_,rng.permutation(r_)).power(f[::3]).max()>=p for _ in range(1000)),'of 1000')
