# prints the kept answers of red-lists2.py, nearest first, only rows within the asked radius
import re,pathlib; R=pathlib.Path(__file__).resolve().parents[2]/'data/candidates/red/raw/vz'
for f in sorted(R.glob('*_R?.tsv')):
    b=f.read_text('latin1') if f.stat().st_size else ''; print('\n##',f.name,len(b),'tables that answered with rows:',end=' '); 
    names=set(re.findall(r'(?m)^#Name:\s*(\S+)',b)); print(len(re.findall(r'(?m)^#Table\s',b)))
    for k in re.split(r'(?m)^#Table\s',b)[1:]:
        L=k.split('\n'); d=[x for x in L[1:] if x and not x.startswith('#')]
        if len(d)<4: continue
        h=[c.strip() for c in d[0].split('\t')]
        for x in d[3:6]: print('  ',L[0].split(':')[0].strip(),' '.join(f'{a}={c.strip()}' for a,c in zip(h,x.split('\t')) if c.strip())[:700])
