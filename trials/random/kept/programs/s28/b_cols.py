# b_cols.py : column names of the DECaPS table (Data Lab)
from net import get
bad=lambda b:b'value="ERROR"' in b
b=get('https://datalab.noirlab.edu/tap/sync','tables2.csv',release='Astro Data Lab',params=dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',QUERY="SELECT schema_name,table_name FROM tap_schema.tables WHERE schema_name IN ('decaps_dr1','decaps_dr2','nsc_dr2','skymapper_dr4','skymapper_dr2','vphas_dr2')"),bad=bad,timeout=200); print(b.decode() if b else 'FAILED')
for t in('decaps_dr2.object','nsc_dr2.object'):
    b=get('https://datalab.noirlab.edu/tap/sync',f'cols_{t}.csv',release='Astro Data Lab',params=dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',QUERY=f"SELECT column_name FROM tap_schema.columns WHERE table_name='{t}'"),bad=bad,timeout=200); print(t,b.decode().split() if b else 'FAILED')
