# Data Lab (NOIRLab): which tables hold the place, DECaPS mean values, NSC single positions of the star and its neighbours (for a motion without Gaia), SkyMapper, VVV/VHS
import runpy,pathlib,sys; N=runpy.run_path(str(pathlib.Path(__file__).with_name('blue-net.py'))); tap,DL=N['tap'],N['DL']; r,d=265.41683,-48.04885
box=lambda s:f"ra BETWEEN {r-s/.6684} AND {r+s/.6684} AND dec BETWEEN {d-s} AND {d+s}"
t=tap(DL,'dl_tables.csv',"SELECT table_name FROM tap_schema.tables"); T=[x['table_name'] for x in t]; print([x for x in T if x.split('.')[0] in('decaps_dr1','decaps_dr2','vhs_dr5','vvv_dr2','skymapper_dr4','skymapper_dr2','nsc_dr2','gaia_dr2','delve_dr2','delve_dr3','erosita_dr1','catwise2020','unwise_dr1','nsc_dr3','vvvx') or 'vvv' in x])
a=tap(DL,'decaps_near.csv',f"SELECT * FROM decaps_dr2.object WHERE {box(.0025)}",timeout=150)
for x in a or []: print('\nDECaPS',{k:v for k,v in x.items() if v not in('','NaN','0','0.0')})
for n,q in (('skymapper','skymapper_dr4.master WHERE raj2000 BETWEEN 265.4138 AND 265.4198 AND dej2000 BETWEEN -48.0509 AND -48.0468'),('skymapper_photo','skymapper_dr4.photometry WHERE ra_img BETWEEN 265.4153 AND 265.4183 AND decl_img BETWEEN -48.0499 AND -48.0478'),('vhs','vhs_dr5.vhs_cat_v3 WHERE ra2000 BETWEEN 265.4138 AND 265.4198 AND dec2000 BETWEEN -48.0509 AND -48.0468'),('catwise',f'catwise2020.main WHERE {box(.0015)}'),('unwise',f'unwise_dr1.object WHERE {box(.0015)}')):
    a=tap(DL,n+'.csv','SELECT * FROM '+q,timeout=150)
    for x in a or []: print('\n',n,{k:v for k,v in x.items() if v not in('','NaN','nan')})
    if a==[]: print('\n',n,'none')
