# a1_list.py : which ZTF exposures cover the place (IRSA metadata), and the choice of 12
from net import *; import csv,io,collections
RA,DE=129.5285,34.7125
b=get('https://irsa.ipac.caltech.edu/ibe/search/ztf/products/sci',dict(POS=f'{RA},{DE}',ct='csv',COLUMNS='obsdate,obsjd,field,ccdid,qid,fid,filtercode,filefracday,seeing,maglimit,imgtypecode,infobits,exptime,ra,dec'),'raw/exposures.csv','ZTF science exposures, public today','exposure list',timeout=170)
R=list(csv.DictReader(io.StringIO(b.decode()))); print(len(R),R[0]); C=collections.Counter((r['field'],r['ccdid'],r['qid'],r['filtercode']) for r in R); print(C)
