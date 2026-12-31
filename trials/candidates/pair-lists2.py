# named variable-star lists one by one: 5 arcsec round the star, and 1 degree round it as a check that the list is there and covers this place
import runpy,pathlib,re
N=runpy.run_path(str(pathlib.Path(__file__).with_name('pair-net.py'))); get,RA,DE=[N[k] for k in('get','RA','DE')]
C={'ASAS-SN variables (II/366)':'II/366/catv2021','ATLAS variables (Heinze 2018)':'J/AJ/156/241/table4','ZTF periodic (Chen 2020)':'J/ApJS/249/18/table2','ZTF suspected (Chen 2020)':'J/ApJS/249/18/table3','CRTS north (Drake 2014)':'J/ApJS/213/9/table3','CRTS south (Drake 2017)':'J/MNRAS/469/3688/table2','TESS eclipsing (Prsa 2022)':'J/ApJS/258/16/tess-ebs','VSX copy':'B/vsx/vsx','Gaia DR3 eclipsing (Mowlavi)':'I/358/veb','Gaia ultracool/rotation':'I/358/vrm','ROSAT 2RXS':'J/A+A/588/A103/cat2rxs','eROSITA eRASS1':'J/A+A/682/A34/erass1-m','Gaia EB with ASAS-SN etc (GCVS)':'B/gcvs/gcvs_cat'}
f=0
for n,c in C.items():
    o=[]
    for tag,rs in (('near',60 if 'ROSAT' in n or 'eRO' in n else 5),('wide',3600)):
        b=get('https://vizier.idia.ac.za/viz-bin/asu-tsv',f"vz/{re.sub('[^A-Za-z0-9]','_',c)}_{tag}.tsv",{'-source':c,'-c':f'{RA}{DE:+}','-c.rs':str(rs),'-out.max':'2000','-out.add':'_r'},timeout=100)
        if b is None: o.append('no answer'); continue
        L=[x for x in b.decode('utf8','replace').split('\n') if x and x[0]!='#']; o.append((max(0,len(L)-3),L[3][:200] if len(L)>3 and tag=='near' else ''))
    print(n,c,o,flush=True)
