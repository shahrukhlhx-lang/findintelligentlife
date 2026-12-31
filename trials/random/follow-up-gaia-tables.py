# all rows of the Gaia DR4 tables about the five stars (three blue stars of look 28, star 3 of look 2, star 3 of look 9)
import runpy,pathlib,csv,io; N=runpy.run_path(str(pathlib.Path(__file__).with_name('follow-up-net.py'))); tap=N['tap']; ESA=N['ESA']
S={'5948368081061985536':'blue1','5948269606056328704':'blue2','5948552249243427456':'blue0','140728898420995584':'look2','220278465909473408':'look9'}
c=tap(ESA,'gaia_dr4_columns.csv',"SELECT table_name,column_name FROM tap_schema.columns WHERE table_name LIKE 'gaiadr4.%' AND column_name='source_id'")
T=sorted({r['table_name'] for r in csv.DictReader(io.StringIO(c))})
skip=('simulation','epoch_','crf4','frame_rot','crowded','dr3_neigh','bright_source')
for t in T:
    if any(s in t for s in skip): continue
    a=tap(ESA,f"g4/{t.split('.')[1]}.csv",f"SELECT * FROM {t} WHERE source_id IN ({','.join(S)})",timeout=200)
    if not a: continue
    L=list(csv.DictReader(io.StringIO(a)))
    if L: print('\n#',t,[S[r['source_id']] for r in L])
    if L and not any(x in t for x in ('gaia_source','all_source_astrometry','all_source_photometry','all_source_flags')):
        for r in L: print('  ',S[r['source_id']],{k:v[:40] for k,v in r.items() if v not in('','null','NaN','false','0','0.0') and not k.endswith('_id') and not k.startswith('solution')})
