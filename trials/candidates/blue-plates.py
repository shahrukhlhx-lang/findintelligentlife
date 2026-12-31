# old photographic plates: digitised sky survey (ESO copy) 5 arcmin round the place, and SuperCOSMOS (Edinburgh) if it answers
import runpy,pathlib; N=runpy.run_path(str(pathlib.Path(__file__).with_name('blue-net.py'))); get=N['get']
for s in ('DSS2-blue','DSS2-red','DSS2-infrared','DSS1'):
    b=get('https://archive.eso.org/dss/dss/image',f'dss_{s}.fits.gz',{'ra':'265.41683','dec':'-48.04885','equinox':'J2000','x':'6','y':'6','Sky-Survey':s,'mime-type':'download-gz-fits'},timeout=90,bad=lambda b:b[:2]!=b'\x1f\x8b'); print(s,b and len(b))
import re
for w in 'JREI': # form of the page: the answer names the file. (A first try with wrong fields got "Unable to complete request".)
    b=get('http://www-wfau.roe.ac.uk/sss/cgi-bin/pixel.cgi',f'scos_{w}.html',dict(coords='17 41 40.04 -48 02 55.9',equinox='2',size='6',waveband=w,gif='0'),post=True,timeout=110); t=(b or b'').decode('latin1'); u=re.findall(r'(?i)href="?([^" >]+)',t); print(w,u[:4],re.sub('<[^>]*>','',t)[:300])
    for x in u:
        if '.fits' in x: g=get(x if x.startswith('http') else 'http://www-wfau.roe.ac.uk'+x,f'scos_{w}.fits'+('.gz' if x.endswith('.gz') else ''),timeout=110); print(len(g or b'')); break
