# R3 in the tables of variable stars of Gaia DR4, and Gaia DR3 (blue and red light, synthetic colours)
import runpy,pathlib,csv,io; X=runpy.run_path(str(pathlib.Path(__file__).with_name('red-net.py'))); tap,R,ESA=X['tap'],X['R'],X['ESA']
I=list(csv.DictReader(open(R/'gaia4_R3.csv')))[0]['source_id']; sh=lambda a:[print('  ',{k:v[:60] for k,v in m.items() if v not in('','null','NaN')}) for m in a or []]
print(I)
for t in ('gaiadr4.vari_summary','gaiadr4.vari_rotation_modulation','gaiadr4.vari_classifier_result','gaiadr4.vari_short_timescale','gaiadr4.vari_flaring_star','gaiadr4.vari_eclipsing_binary','gaiadr4.vari_compact_companion','gaiadr4.nss_multiplicity','gaiadr3.gaia_source','gaiadr3.synthetic_photometry_gspc','gaiadr3.vari_summary'):
    a=tap(ESA,f"g_{t.replace('.','_')}.csv",f'SELECT * FROM {t} WHERE source_id={I}'); print(t,None if a is None else len(a)); sh(a)
