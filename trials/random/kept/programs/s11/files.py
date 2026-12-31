# files.py <shot> : which DR4 light-curve files hold the picked stars, and their size (local list only)
import sys,csv; sys.path.insert(0,'..'); from gaiabulk import files,region
import collections
I=sorted({r['source_id'] for r in csv.DictReader(open(f'../s{sys.argv[1]}/picked.csv'))},key=int); C=collections.Counter()
for i in I: C[tuple(files(int(i)))]+=1
for k,v in C.items(): print(v,k)
print(len(I),I[0],I[-1])
