# d_dir.py : file names and sizes of the eROSITA tile 129159 at HEASARC (directory pages only)
from fetch import get; import re
B='https://heasarc.gsfc.nasa.gov/FTP/srg/data/erosita/erass1/obs/159/129/'
def walk(p,n=0):
    b=get(B+p,'raw/dir/'+(p.replace('/','_') or 'root')+'.html','eROSITA DR1'); s=(b or b'').decode()
    for h,sz in re.findall(r'<a href="([^"?/][^"]*)">.*?</a>.*?(?:\d\d:\d\d)\s*(?:</td><td[^>]*>)?\s*([\d.]+[KMG]?|-)',s):
        print(p+h,sz)
        if h.endswith('/') and n<3: walk(p+h,n+1)
walk('')
