# tables of white dwarf brightness (Montreal group, Bedard 2020 and later) and DECam filter curves (Spanish Virtual Observatory)
import runpy,pathlib; N=runpy.run_path(str(pathlib.Path(__file__).with_name('blue-net.py'))); get=N['get']
for t in ('Table_DA','Table_DB','Table_Mass_0.20','Table_Mass_0.30','Table_Mass_0.40','Table_Mass_0.60'):
    b=get('https://www.astro.umontreal.ca/~bergeron/CoolingModels/Tables/'+t,f'mont/{t}.txt',timeout=90,maxmb=8); print(t,b and len(b))
print(get('x','mont/Table_Mass_0.60.txt')[:1500].decode())
for f in 'grizY':
    b=get('https://svo2.cab.inta-csic.es/theory/fps/getdata.php',f'filt/{f}.txt',dict(format='ascii',id='CTIO/DECam.'+f),timeout=90); print(f,b and (len(b),b[:40]))
