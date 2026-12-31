# could the star have entered the lists of Gentile Fusillo 2021 (reduced proper motion extension) and Culpan 2022? Limits typed from the papers (eqs. 23 to 30; table 2). Also neighbours and mean motion of the field.
import csv,pathlib,numpy as np; R=pathlib.Path(__file__).resolve().parents[2]/'data/candidates/blue/raw'
L=list(csv.DictReader(open(R/'gaia3_field_irsa.csv'))); f=lambda x,k:float(x[k]) if x[k] else np.nan; I='5948368081061985536'; s=[x for x in L if x['source_id']==I][0]
r=np.array([np.hypot((f(x,'ra')-f(s,'ra'))*.66844,f(x,'dec')-f(s,'dec'))*3600 for x in L]); print({k:v for k,v in s.items()})
G,c,pm=f(s,'phot_g_mean_mag'),f(s,'bp_rp'),np.hypot(f(s,'pmra'),f(s,'pmdec')); H=G+5*np.log10(pm/1000)+5; n=(r<np.sqrt(50/np.pi)*60).sum()
C0=f(s,'phot_bp_rp_excess_factor'); ck=C0-(1.154360+.033772*c+.032277*c*c); sg=.0059898+8.817481e-12*G**7.618399; e=np.hypot(f(s,'pmra')*f(s,'pmra_error'),f(s,'pmdec')*f(s,'pmdec_error'))/pm
print(f'H {H:.2f}, colour {c}, excess corrected {ck:.4f} = {ck/sg:.1f} sigma, pm/err {pm/e:.0f}, sigma5d {f(s,"astrometric_sigma5d_max")}, sources in 50 arcmin2: {n}')
print('white dwarf extension: H >',10+7*c,H>10+7*c,'| parallax/error <=1',f(s,'parallax')/f(s,'parallax_error')<=1,'| density < 800',n<800,'| sigma5d < 1.5',f(s,'astrometric_sigma5d_max')<1.5,'| excess < 3 sigma',abs(ck)<3*sg,'| pm/err > 10',pm/e>10)
wd=342.5*c**4+40.8*c**3+13.7*c*c+4.6*c+14.7; near=(r<5)&(r>.1); F=[f(x,'phot_g_mean_flux') for x,q in zip(L,near) if q]; F0=f(s,'phot_g_mean_flux'); print(f'subdwarf list: H < {wd:.2f} (against white dwarfs) {H<wd} | neighbours within 5": {near.sum()}, own share of light {F0/(F0+sum(F)):.2f} (needs 0.70)')
for x,q in sorted(zip(L,r),key=lambda t:t[1])[:9]: print('  %.2f" G %s bp_rp %s plx %s pm %s %s'%(q,x['phot_g_mean_mag'],x['bp_rp'],x['parallax'],x['pmra'],x['pmdec']))
g=[(f(x,'pmra'),f(x,'pmdec')) for x in L if f(x,'phot_g_mean_mag')<18.5 and x['pmra']]; g=np.array(g); m=np.median(g,0); sd=1.4826*np.median(abs(g-m),0); print('field mean motion',m,'spread',sd,'n',len(g),'star minus field',f(s,'pmra')-m[0],f(s,'pmdec')-m[1])
