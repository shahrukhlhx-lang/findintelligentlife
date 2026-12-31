# Gaia DR4 DataLink: light curves, small spectra, single velocities of the five stars. One question each kind.
import runpy,pathlib,zipfile,io; N=runpy.run_path(str(pathlib.Path(__file__).with_name('follow-up-net.py'))); get=N['get']; R=N['R']
I='5948368081061985536,5948269606056328704,5948552249243427456,140728898420995584,220278465909473408'
for k in ('EPOCH_PHOTOMETRY','XP_SAMPLED','XP_CONTINUOUS','EPOCH_RV'):
    b=get('https://gea.esac.esa.int/data-server/data',f'dl_{k}.zip',dict(ID=I,RETRIEVAL_TYPE=k,RELEASE='Gaia DR4',DATA_STRUCTURE='INDIVIDUAL',FORMAT='csv',VALID_DATA='false'),timeout=100,tries=1)
    if b: print(k,len(b),b[:4]); 
    if b and b[:2]==b'PK':
        z=zipfile.ZipFile(io.BytesIO(b)); [print('  ',i.filename,i.file_size) for i in z.infolist()]; print(z.read(z.namelist()[0])[:700].decode())
