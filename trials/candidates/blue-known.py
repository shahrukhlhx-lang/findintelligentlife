# step 1 and first part of 2: SIMBAD, all of VizieR (5 arcsec), Gaia DR4, DR3, DR2 at the place
import runpy,pathlib; N=runpy.run_path(str(pathlib.Path(__file__).with_name('blue-net.py'))); tap,viz,ESA,SIM=N['tap'],N['viz'],N['ESA'],N['SIM']
r,d=265.41683,-48.04885; I=5948368081061985536; cir=f"1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{r},{d},%s))"
print('SIMBAD 30":',tap(SIM,'simbad.csv',f"SELECT main_id,otype,ra,dec,nbref FROM basic WHERE {cir%0.0084}"))
print('VizieR all, 5":'); o=viz('all5.tsv',{'-source':'','-c':f'{r}{d:+}','-c.rs':'5','-out.max':'20','-out.add':'_r','-out.form':'|','-sort':'_r'},timeout=300)
for t,x in o or []: print('  ',t,{k:v for k,v in x.items() if v} if o else '')
a=tap(ESA,'dr4_star.csv',f"SELECT * FROM gaiadr4.gaia_source WHERE source_id={I}",timeout=200)
for x in a or []: print('\nDR4',{k:v for k,v in x.items() if v not in('','null','NaN','false')})
c='source_id,ra,dec,parallax,parallax_error,pmra,pmra_error,pmdec,pmdec_error,ruwe,phot_g_mean_mag,bp_rp'
for n,t in (('dr4','gaiadr4.gaia_source'),('dr3','gaiadr3.gaia_source'),('dr2','gaiadr2.gaia_source')):
    a=tap(ESA,n+'_near.csv',f"SELECT {c.replace('ruwe','1 AS ruwe') if n=='dr2' else c} FROM {t} WHERE {cir%0.0056}",timeout=200); print('\n',n,'within 20"')
    for x in a or []: x['sep']=round((((float(x['ra'])-r)*.6684)**2+(float(x['dec'])-d)**2)**.5*3600,2); print('  ',list(x.values()))
