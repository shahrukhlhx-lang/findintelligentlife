# which of the asked lists really answered (their heading is in the answer)? an unknown name would look like "none found"
import runpy,pathlib,re; D=pathlib.Path(__file__).resolve(); G=runpy.run_path(str(D.with_name('blue-lists.py')))['G']; R=D.parents[2]/'data/candidates/blue/raw/vz'
for n,s in G.items():
    p=R/(n.replace(' ','_')+'.tsv')
    if not p.exists() or p.stat().st_size==0: print('##',n,': no answer yet'); continue
    t=p.read_text(errors='replace'); nm=set(re.findall(r'(?m)^#Name:\s*(\S+)',t)); ti=dict(re.findall(r'(?m)^#Name:\s*(\S+)\n#Title:\s*(.*)',t)); hit={x.rsplit('/',1)[0] for x in ()}
    print('##',n); 
    for q in s.split():
        k=[a for a in nm if a==q or a.startswith(q+'/')]; print('   ',q,'answered' if k else 'NOT IN THE ANSWER',ti.get(q,'')[:80])
