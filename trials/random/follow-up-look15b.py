import runpy,pathlib; N=runpy.run_path(str(pathlib.Path(__file__).with_name('follow-up-net.py'))); X=runpy.run_path(str(pathlib.Path(__file__).with_name('follow-up-lists.py'))); tap,get=N['tap'],N['get']; r,d=41.26321,1.74944
def p(t,x,n=1500): print('\n##',t,'\n',(x if x is not None else 'NO ANSWER')[:n],flush=True)
C='https://casda.csiro.au/casda_vo_tools/tap/sync'
for t in ('AS110.racs_dr1_sources_galacticcut_v2021_08_v02','AS110.racs_mid_sources_v01','AS110.racs_high_sources_v01','AS110.racs_mid_25arcsec_sources_v01'):
    b=get(C,f"casda15_{t.split('.')[1]}.csv",dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',QUERY=f"SELECT * FROM {t} WHERE 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{r},{d},0.012))"),timeout=60); p(t,b and b.decode()[-700:])
for t in ('euclid_dr1_mer_catalogue_wide_survey',):
    p(t,tap(N['IRSA'],'euclid15.csv',f"SELECT TOP 5 object_id,ra,dec FROM {t} WHERE CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{r},{d},0.003))=1",timeout=60))
for q in (('seip','slphotdr4'),):
    p('Spitzer source list',tap(N['IRSA'],'seip15.csv',f"SELECT TOP 5 * FROM {q[1]} WHERE CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{r},{d},0.003))=1",timeout=60))
p('HEASARC list of pointings',tap(N['HEA'],'hea15.csv',f"SELECT TOP 5 name,ra,dec FROM xmmssc WHERE 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{r},{d},0.02))",timeout=60))
for a in (('J/ApJS/255/30/comp',15,'vlass'),('VIII/92/first14',30,'first'),('VIII/65/nvss',60,'nvss'),('II/367/vhs_dr5',5,'vhs'),('II/319/las9',5,'ukidss'),('IX/69',30,'4xmm')): X['show']('look15',*a)
