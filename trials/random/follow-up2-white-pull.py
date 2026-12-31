# C: Gaia DR4 small spectra (coefficients) of the chosen stars, page by page; for star 2 of look 28 and the first blue star also the correlations
import runpy,pathlib,csv,io,re,numpy as np,pickle,sys; Q=pathlib.Path(__file__).parent; N=runpy.run_path(str(Q/'follow-up2-net.py')); H=N['H']; G=N['store'](); P=runpy.run_path(str(Q/'follow-up2-page.py'))['page']; P.F=G['F']; L=list(csv.DictReader(open(H/'white-chosen.csv'))); n=int(sys.argv[1])
D=[]
for j,a in enumerate(L):
    b=N['get'](N['IRSA'],f'white_dr3_{j}.csv',dict(QUERY=f"SELECT source_id,ra,dec,parallax,parallax_error,pm,phot_g_mean_mag,bp_rp FROM gaia_dr3_source WHERE CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{float(a['ra'])},{float(a['dec'])},0.0011))=1",FORMAT='csv'),bad=N['err'],timeout=120); D+=list(csv.DictReader(io.StringIO((b or b'').decode())))
o=H/'white_xp.pkl'; X=pickle.load(open(o,'rb')) if o.exists() else {}
B=['bp_coefficients.list.element','bp_coefficient_errors.list.element','rp_coefficients.list.element','rp_coefficient_errors.list.element']; C2=['bp_coefficient_correlations.list.element','rp_coefficient_correlations.list.element']
T=[('blue2',G['S']['blue2'],B+C2,None),('blue0',G['S']['blue0'],B+C2,None)]
for a in L:
    m=[d for d in D if np.hypot((float(d['ra'])-float(a['ra']))*np.cos(np.radians(float(a['dec']))),float(d['dec'])-float(a['dec']))*3600<4 and abs(float(d['phot_g_mean_mag'])-float(a['G']))<.5]
    if not m: print(a['name'],'no Gaia star'); continue
    if int(a['pair'])<n: T.append((a['name'],int(m[0]['source_id']),B,(a,m[0])))
for nm,i,c,x in T:
    if nm in X: continue
    r=G['find']('Spectroscopy/XpContinuousMeanSpectrum',i)
    if not r: print(nm,'not found'); continue
    f,g=r[1],r[2]; s=f.read_row_group(g,columns=['source_id'],use_threads=False)['source_id'].to_numpy(); k=np.flatnonzero(s==i)
    if not len(k): print(nm,i,'no small spectrum in DR4'); X[nm]=None; continue
    v=P(r,[int(k[0])],c); q=f.read_row_group(g,columns=['bp_n_relevant_bases','rp_n_relevant_bases','bp_standard_deviation','rp_standard_deviation'],use_threads=False).to_pydict(); X[nm]=dict(id=i,info=x,**{c_:v[c_][int(k[0])] for c_ in c},**{a:z[k[0]] for a,z in q.items()}); pickle.dump(X,open(o,'wb')); print(nm,i,x and (x[0]['group'],x[1]['parallax'][:5],x[1]['parallax_error'][:5],x[1]['bp_rp'][:6]),[len(X[nm][c_]) for c_ in c],'MB',round(N['total']()/1e6,1),flush=True)
