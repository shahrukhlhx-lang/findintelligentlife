# C: choice of the known stars by the rule of the plan, before any Gaia spectrum of them is asked. Saves white-chosen.csv
import runpy,pathlib,csv,io,re,numpy as np; N=runpy.run_path(str(pathlib.Path(__file__).with_name('follow-up2-net.py'))); get=N['get']; H=N['H']; V='https://vizier.idia.ac.za/viz-bin/asu-tsv'
def tab(name,p):
    t=get(V,'vz/'+name,p,timeout=170).decode('latin1'); L=[l for l in t.splitlines() if l and not l.startswith('#')]; h=[x.strip() for x in L[0].split('\t')]; return [dict(zip(h,[x.strip() for x in l.split('\t')])) for l in L[3:]]
A=tab('wd_hot.tsv',{'-source':'J/ApJS/204/5/table2','-out':'SDSS,RAJ2000,DEJ2000,gmag,rmag,Ag,Teff,e_Teff,log(g),Type,SNg,q_Nsp,m_Nsp','Teff':'>30000','gmag':'15..18.7','-out.max':'5000'}); print('white dwarfs above 30,000 K',len(A)); A=[a for a in A if a['Type']=='DA' and float(a['Teff'])>30000]
B=tab('sd_known.tsv',{'-source':'J/A+A/635/A193/sdcatdr2','-out':'Name,GaiaDR2,RAJ2000,DEJ2000,SpClass,Gmag,Teff,logg,E(B-V),GMAG','Gmag':'15..18.5','E(B-V)':'<0.1','-out.max':'9000'}); print('hot subdwarfs',len(B)); from collections import Counter; print(Counter(b['SpClass'] for b in B).most_common(12)); B=[b for b in B if re.fullmatch(r'(He-)?sd(O|B|OB)',b['SpClass']) and b['GaiaDR2']]; print('single class',len(B))
u={}
for a in A: 
    k=(round(float(a['RAJ2000']),3),round(float(a['DEJ2000']),3)); 
    if k not in u or float(a['SNg'])>float(u[k]['SNg']): u[k]=a
A=list(u.values()); g=lambda a:float(a['gmag'])+.13; ea=lambda a:float(a['Ag'])/3.793 # about G for very blue stars, dust as in SDSS
A=[a for a in A if ea(a)<.1 and 15<=g(a)<=18.5]; print('usable white dwarfs',len(A))
P=sorted((abs(g(a)-float(b['Gmag']))+10*abs(ea(a)-float(b['E(B-V)'])),float(a['RAJ2000']),i,j) for i,a in enumerate(A) for j,b in enumerate(B)); us=set(); vs=set(); O=[]
for d,_,i,j in P:
    if i in us or j in vs: continue
    us.add(i); vs.add(j); O.append((d,A[i],B[j]))
    if len(O)==8: break
with open(H/'white-chosen.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow('pair,group,name,ra,dec,G,E(B-V),Teff,logg,class,gaia_dr2'.split(','))
    for n,(d,a,b) in enumerate(O): w.writerow([n,'white dwarf',a['SDSS'],a['RAJ2000'],a['DEJ2000'],round(g(a),2),round(ea(a),3),a['Teff'],a['log(g)'],a['Type'],'']); w.writerow([n,'hot subdwarf',b['Name'],b['RAJ2000'],b['DEJ2000'],b['Gmag'],b['E(B-V)'],b['Teff'],b['logg'],b['SpClass'],b['GaiaDR2']])
print(open(H/'white-chosen.csv').read())
