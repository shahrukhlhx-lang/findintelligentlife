# named lists one by one (South African copy of VizieR), small circles; 'wide' = is the list there and does it cover the place (1 degree, first 20 lines)
import runpy,pathlib,re
D=pathlib.Path(__file__).resolve().parent; N=runpy.run_path(str(D/'slow-net.py')); get,S=N['get'],N['S']
C={'ASAS-SN variables':'II/366/catv2021','ATLAS variables':'J/AJ/156/241/table4','ZTF periodic':'J/ApJS/249/18/table2','ZTF suspected':'J/ApJS/249/18/table3','Gaia DR3 rotation':'I/358/vrot','Gaia DR3 short':'I/358/vst','GCVS':'B/gcvs/gcvs_cat','WDS':'B/wds/wds','2RXS':'J/A+A/588/A103/cat2rxs','eRASS1':'J/A+A/682/A34/erass1-m','Chandra CSC2':'IX/57/csc2master','RAVE DR6':'III/283/ravedr6'}
fails=0
for n,c in C.items():
    o=[]
    for s,v in S.items():
        rs=60 if n in('2RXS','eRASS1') else 5
        b=get('https://vizier.idia.ac.za/viz-bin/asu-tsv',f"vz/{re.sub('[^A-Za-z0-9]','_',c)}_{s}.tsv",{'-source':c,'-c':f"{v['ra']}{v['de']:+}",'-c.rs':str(rs),'-out.max':'5','-out.add':'_r'},timeout=25)
        if b is None: fails+=1; o.append(s+' no answer'); continue
        L=[x for x in b.decode('utf8','replace').split('\n') if x and x[0]!='#']; o.append(s+': '+(dict(zip(L[0].split('\t'),L[3].split('\t'))).__str__()[:520] if len(L)>3 else 'none'))
    print(n,o,flush=True)
