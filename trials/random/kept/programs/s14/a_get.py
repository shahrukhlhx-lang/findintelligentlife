# a_get.py : shot 14: which plates does STScI offer here, and their FITS pictures, 24 x 24 arcmin
import sys; sys.path.insert(0,'../s11'); from lib import *; from astropy.io import fits
for v in ('poss2ukstu_blue','poss2ukstu_red','poss2ukstu_ir','poss1_red','poss1_blue','quickv'):
    f=get(14,'https://archive.stsci.edu/cgi-bin/dss_search',f'{v}.fits',dict(v=v,r='132.5070',d='-64.0686',e='J2000',h='24',w='24',f='fits',c='none'),release='DSS '+v,timeout=200,tries=3)
    if not f: continue
    try: h=fits.open(f)[0].header; print(v,f.stat().st_size,h['NAXIS1'],h['NAXIS2'],[h.get(k) for k in('SURVEY','REGION','PLATEID','DATE-OBS','EXPOSURE','EMULSION','FILTER','PLTSCALE','XPIXELSZ','TELESCOP')])
    except Exception as e: print(v,'no picture:',f.read_bytes()[:200],e)
