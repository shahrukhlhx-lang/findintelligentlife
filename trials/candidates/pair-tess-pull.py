# TESS pictures round the star (TESScut, 7 x 7 pixels), every sector there is, 10 seconds between questions (limit of ten in pair-net.py)
import runpy,pathlib,json; N=runpy.run_path(str(pathlib.Path(__file__).with_name('pair-net.py'))); get,RA,DE=[N[k] for k in('get','RA','DE')]
b=get('https://mast.stsci.edu/tesscut/api/v0.1/sector','tess_sectors.json',{'ra':RA,'dec':DE}); print(b); S=[int(r['sector']) for r in json.loads(b)['results']]
for s in S:
    x=get('https://mast.stsci.edu/tesscut/api/v0.1/astrocut',f'tess_{s:03d}.zip',dict(ra=RA,dec=DE,x=7,y=7,sector=s),timeout=300); print(s,x and len(x)/1e6,flush=True)
