# C: published lists of white dwarfs and hot subdwarfs with spectra (VizieR, copy in South Africa): columns first
import runpy,pathlib; N=runpy.run_path(str(pathlib.Path(__file__).with_name('follow-up2-net.py'))); get=N['get']; V='https://vizier.idia.ac.za/viz-bin/asu-tsv'
for s in ('J/A+A/662/A40','J/A+A/635/A193','J/ApJS/204/5','J/MNRAS/508/3877'):
    b=get(V,'vz/'+s.replace('/','_')+'.tsv',{'-source':s,'-out.max':'3','-out.all':'1'},timeout=120); t=(b or b'').decode('latin1'); print('\n###',s,len(t)); print('\n'.join(l[:400] for l in t.splitlines() if l.startswith(('#Name','#Title','#Column')) or (l and not l.startswith('#')))[:6500])
