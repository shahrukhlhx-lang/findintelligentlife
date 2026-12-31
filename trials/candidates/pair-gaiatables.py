# every Gaia DR4 and DR3 variable table about the star
import runpy,pathlib,csv,io
N=runpy.run_path(str(pathlib.Path(__file__).with_name('pair-net.py'))); tap,ESA,SID,ROOT=[N[k] for k in('tap','ESA','SID','ROOT')]
c=tap(ESA,'gaia_columns.csv',"SELECT table_name,column_name FROM tap_schema.columns WHERE column_name='source_id' AND (table_name LIKE 'gaiadr4.%' OR table_name LIKE 'gaiadr3.vari%')")
T=sorted({r['table_name'] for r in csv.DictReader(io.StringIO(c or ''))}); print(len(T),T)
bad=0
for t in T:
    if any(s in t for s in ('simulation','epoch_','crf4','frame_rot','crowded','neigh','bright_source','commanded')): continue
    a=tap(ESA,f"g/{t}.csv",f"SELECT * FROM {t} WHERE source_id={SID}",timeout=120,tries=2)
    if a is None: print(t,'no answer'); bad+=1; 
    if bad>=4: break
    for r in csv.DictReader(io.StringIO(a or '')): print('\n#',t,{k:v[:30] for k,v in r.items() if v not in('','null','NaN','false','0','0.0') and not k.startswith('solution')})
