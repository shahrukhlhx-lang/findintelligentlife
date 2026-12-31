# a3_vlass.py : cut-outs (0.2 degree circle) of the four VLASS quick-look passes from CADC; the size is read before loading (limit 14 MB each)
from net import *; import csv,re,io
from astropy.io.votable import parse
from astropy.io import fits
H='https://ws.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/caom2ops/'
for r in csv.DictReader(open('raw/cadc.csv')):
    if 'J165139' not in r['productID']: continue
    e=r['productID'][5:8]; b=get(H+'datalink',dict(ID=r['publisherID']),f'raw/dl_{e}.xml','CADC today','file list',timeout=60)
    u=[x for x in re.findall(r'nrao:VLASS/[^<"\s]+?\.fits',b.decode()) if 'rms' not in x]; print(e,sorted(set(re.findall(r'nrao:VLASS/[^<"\s]+?\.fits',b.decode()))))
    if u: 
        x=get(H+'sync',dict(ID=u[0],CIRCLE='253.3258 -31.7403 0.2'),f'raw/vlass_{e}.fits',f'VLASS quick look pass {e}','picture cut-out',timeout=170,maxmb=14)
        if x: h=fits.open(io.BytesIO(x))[0].header; print(len(x)/1e6,'MB',h['NAXIS1'],h['NAXIS2'],h.get('DATE-OBS'),'beam',h.get('BMAJ',0)*3600,h.get('BMIN',0)*3600)
print('MB',total())
