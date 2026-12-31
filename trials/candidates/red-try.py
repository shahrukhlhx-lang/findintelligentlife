# tries: tarball of single exposures of the Legacy Surveys viewer, once more with other words; list of single DECam pictures (SIA of the Data Lab)
import runpy,pathlib,sys; X=runpy.run_path(str(pathlib.Path(__file__).with_name('red-net.py'))); get=X['get']
b=get('https://www.legacysurvey.org/viewer/exposures-tgz/','tgz/R3.tgz',dict(ra='296.84994',dec='-56.43883',size=60,layer='ls-dr10-south'),timeout=200); print(None if b is None else len(b))
for w in ('R1','R3'):
    r,d=X['P'][w]; b=get('https://datalab.noirlab.edu/sia/nsa',f'sia_{w}.xml',dict(POS=f'{r},{d}',SIZE='0.001',VERB=2),timeout=110); print(w,None if b is None else (len(b),b[:300]))
