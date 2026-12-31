# links.py url... : opens each public link once and writes the answer into queries.csv
from net import *; import sys
for u in sys.argv[1:]: b=get(u,release='public link',note='opened once for the shot file',tries=2,headers={'Range':'bytes=0-200000'} if u.endswith('parquet') else {}); print(len(b) if b else 'NO ANSWER',u)
