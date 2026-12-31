# R3 in Gaia DR4: all columns that are filled; light curve and small spectrum; which tables know it
import runpy,pathlib,csv,io,zipfile; X=runpy.run_path(str(pathlib.Path(__file__).with_name('red-net.py'))); get,tap,R,ESA=X['get'],X['tap'],X['R'],X['ESA']
m=list(csv.DictReader(open(R/'gaia4_R3.csv')))[0]; I=m['source_id']; print({k:v[:14] for k,v in m.items() if v not in('','null','NaN')})
for k in ('EPOCH_PHOTOMETRY','XP_SAMPLED','XP_CONTINUOUS'):
    b=get('https://gea.esac.esa.int/data-server/data',f'dl_{k}.zip',dict(ID=I,RETRIEVAL_TYPE=k,RELEASE='Gaia DR4',DATA_STRUCTURE='INDIVIDUAL',FORMAT='csv',VALID_DATA='false'),timeout=100)
    print(k,None if b is None else len(b))
    if b and b[:2]==b'PK':
        z=zipfile.ZipFile(io.BytesIO(b)); [print('  ',i.filename,i.file_size) for i in z.infolist()]; print(z.read(z.namelist()[0])[:900].decode())
c=tap(ESA,'gaia_vari_tables.csv',"SELECT table_name FROM tap_schema.tables WHERE table_name LIKE 'gaiadr4.vari%' OR table_name LIKE 'gaiadr4.%binar%' OR table_name LIKE 'gaiadr4.nss%'"); print([x['table_name'] for x in c or []])
