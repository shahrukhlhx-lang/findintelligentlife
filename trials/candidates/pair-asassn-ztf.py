# ADDED 1 January 2027, so that others can repeat pair-asassn-test.py: ZTF's object lines (name, place, number of good points, middle brightness) for our pair and the comparison stars. IRSA, public. Coordinates only. They give the known g brightness.
import csv,pathlib,time,urllib.parse,urllib.request
D=pathlib.Path(__file__).parent; O=D.parents[1]/'data/candidates/pair/asassn'; O.mkdir(parents=True,exist_ok=True)
P=[('ours',139.95098,-15.71917)]+[('s%02d'%int(r['nr']),float(r['ra']),float(r['dec'])) for r in csv.DictReader(open(D/'pair-asassn-stars.csv'))]
for n,ra,de in P:
    f=O/f'ztfobj_{n}.csv'
    if f.exists(): continue
    q=f"SELECT oid,ra,dec,filtercode,field,ngoodobsrel,medianmag FROM ztf_objects_dr24 WHERE CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{ra},{de},{1.5/3600}))=1"
    f.write_bytes(urllib.request.urlopen('https://irsa.ipac.caltech.edu/TAP/sync?'+urllib.parse.urlencode({'QUERY':q,'FORMAT':'csv'}),timeout=90).read()); print(n,f.stat().st_size); time.sleep(1)
