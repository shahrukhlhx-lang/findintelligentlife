# b_list.py : file list (names, sizes) of the XMM observation and the Chandra observations at HEASARC
from net import get
import re
for n,u in(('xmm_dir.html','https://heasarc.gsfc.nasa.gov/FTP/xmm/data/rev0/0604810101/PPS/'),('ch10383.html','https://heasarc.gsfc.nasa.gov/FTP/chandra/data/byobsid/3/10383/primary/'),('ch19354.html','https://heasarc.gsfc.nasa.gov/FTP/chandra/data/byobsid/4/19354/primary/'),('ch1635.html','https://heasarc.gsfc.nasa.gov/FTP/chandra/data/byobsid/5/1635/primary/')):
    b=get(u,n,release='HEASARC archive listing'); L=re.findall(r'href="([^"?/]+)">.*?(\d{4}-\d\d-\d\d \d\d:\d\d)\s*(?:</td><td[^>]*>)?\s*([\d.]+[KMG]?)',b.decode()) if b else []
    print(n,len(L))
    for a in L:
        if n[0]=='c' or re.search(r'IMAGE_|EXPMAP|EXPOSU|OBSMLI|EVLI|EPX|DETMSK|BGMAP',a[0]): print('  ',a[0],a[2])
