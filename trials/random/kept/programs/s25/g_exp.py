# g_exp.py : which single exposures lie at the two marks (page of the Legacy viewer), their addresses, no picture yet
from fetch import get; import re
for n,r,d in (('blue',161.0640,-31.0301),('green',160.9384,-30.9622)):
    b=get('https://www.legacysurvey.org/viewer/exposures/',f'raw/exp_{n}.html','Legacy Survey DR10',dict(ra=r,dec=d,layer='ls-dr10')).decode(); print('=====',n); 
    for m in re.finditer(r'CCD\s*(?:<[^>]*>)*\s*decam ([griz]) (\d+) (\w+)\s*(?:<[^>]*>)*, ([\d.]+) sec.*?observed ([\d-]+ @ [\d:.]+) = MJD ([\d.]+)',b,re.S):
        if m[1] in 'gr': print(*m.groups())
    print(sorted({re.sub(r'\d+','N',x) for x in re.findall(r'(?:src|href)="([^"]+)"',b)})[:30]); print([x for x in re.findall(r'(?:src|href)="([^"]+)"',b) if 'cutout' in x or 'ssd' in x][:4])
