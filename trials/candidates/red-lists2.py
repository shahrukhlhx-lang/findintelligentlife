# other surveys and lists by name (VizieR's copy in South Africa; the question for all tables at once had come back empty after two minutes, that is no answer), and IRSA
import runpy,pathlib,csv,io; X=runpy.run_path(str(pathlib.Path(__file__).with_name('red-net.py'))); viz,P,tap=X['viz'],X['P'],X['tap']
G={'light':('II/367/vhs_dr5 II/371/des_dr2 II/379/smssdr4 II/365/catwise II/328/allwise II/246/out II/363/unwise II/357/des_dr1',4),
'uv_x':('II/335/galex_ais II/312/ais II/339/uvotssc1 II/378/uvotssc2 J/A+A/682/A34/erass1-m J/A+A/682/A34/erass1-s IX/69 IX/68 IX/11',20),
'kinds':('J/MNRAS/508/3877/maincat J/A+A/662/A40 J/MNRAS/506/5201 J/MNRAS/458/3808 J/A+A/674/A41 VII/294 B/wd B/cb B/vsx/vsx J/A+A/674/A14 J/A+A/674/A25 J/A+A/677/A137 I/358 J/ApJ/914/L18 J/MNRAS/497/1547 J/AJ/156/241',5)}
for w,(r,d) in P.items():
    for k,(s,rad) in G.items():
        a=viz(f'{k}_{w}.tsv',[('-source',s),('-c',f'{r}{d:+}'),('-c.rs',str(rad)),('-out.all','1'),('-out.max','10')],timeout=110); print('\n##',w,k,None if a is None else len(a))
        for t,m in a or []: print('  ',t,' '.join(f'{x}={v}' for x,v in m.items() if v)[:900])
a=viz('uv_wide4.tsv',[('-source','II/335/galex_ais II/339/uvotssc1 II/378/uvotssc2'),('-c','296.850001-56.440001'),('-c.rs','1200'),('-out.all','1'),('-out.max','300')],timeout=110); print('ultraviolet within 20 arcmin of R3',None if a is None else len(a)); [print('  ',t,str(m)[:300]) for t,m in (a or [])[:3]]
a=viz('gaia_R4.tsv',[('-source','I/355/gaiadr3'),('-c','296.63567-56.41587'),('-c.rs','3'),('-out.all','1')],timeout=60); print('the other too green star in Gaia DR3',[{k:m.get(k) for k in('Source','Plx','e_Plx','pmRA','pmDE','Gmag','BP-RP','RUWE')} for t,m in a or []])
