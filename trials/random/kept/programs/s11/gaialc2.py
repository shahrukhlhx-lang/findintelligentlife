# gaialc2.py <shot> <picked.csv> <per question> : like gaialc.py, smaller questions, one try each, so that a broken server costs little time
import sys; import gaialc as g; from lib import *; import csv
n,p,k=sys.argv[1],sys.argv[2],int(sys.argv[3]); I=sorted({r['source_id'] for r in csv.DictReader(open(p))}); bad=0
for a in range(0,len(I),k):
    f=get(n,'https://gea.esac.esa.int/data-server/data',f'lc_{k}x{a//k:02d}.bin',dict(RETRIEVAL_TYPE='EPOCH_PHOTOMETRY',FORMAT='csv',ID=','.join('Gaia DR4 '+i for i in I[a:a+k])),release='Gaia DR4 epoch photometry',timeout=150,tries=1); bad=bad+1 if not f else 0; print(a,f and f.stat().st_size,flush=True)
    if bad==3: print('server given up'); break
c=g.curves(n); print(len(c),'curves of',len(I),sorted(len(v) for v in c.values()))
