# c_get.py : XMM pictures (counts, exposure) and Chandra event lists from HEASARC. No source lists are loaded here (they come after the first look).
from net import get,total
X='https://heasarc.gsfc.nasa.gov/FTP/xmm/data/rev0/0604810101/PPS/'
for c in('M1S001','M2S002','PNS003'):
    for k in('IMAGE_1000','IMAGE_2000','IMAGE_3000','IMAGE_4000','IMAGE_5000','EXPMAP2000','EXPMAP3000','EXPMAP4000'):
        b=get(f'{X}P0604810101{c}{k}.FTZ',f'xmm_{c}_{k}.fits.gz',release='XMM-Newton pipeline, obs 0604810101, HEASARC copy, file date Feb 2025')
for g,o,n in((3,10383,'N003'),(4,19354,'N002'),(5,1635,'N004')):
    get(f'https://heasarc.gsfc.nasa.gov/FTP/chandra/data/byobsid/{g}/{o}/primary/acisf{o:05d}{n}_evt2.fits.gz',f'ch_{o}_evt2.fits.gz',release=f'Chandra archive, obs {o}, {n}')
print('MB',total()/1e6)
