# control added after seeing data: how near are other objects of each list? CORRECTION: I first thought VHS was empty in this copy; that was a misreading, its rows are in light.tsv. And a 0 here is NOT safe: in questions for many lists at once, lists that surely have objects there (VHS, SkyMapper) also show 0. Single questions: blue-lists-single.py
import runpy,pathlib,re; D=pathlib.Path(__file__).resolve(); B=runpy.run_path(str(D.with_name('blue-lists.py'))); G,get,N=B['G'],B['get'],B['N']; err=lambda b:len(b)<50
W={'light':3,'positions and motions':3,'gaia':3}
rare={'white dwarfs','hot subdwarfs','fast stars','gas-drawing pairs and variables','spectra'}
for n,s in G.items():
    if n=='positions and motions': continue
    for part in ([s.split()[i:i+6] for i in range(0,len(s.split()),6)]):
        rm=W.get(n,120 if n in rare else 30); b=get(N['VZ'],f'vz/control2_{n.replace(" ","_")}_{part[0].replace("/","_")}.tsv',[('-source',' '.join(part)),('-c','265.41683-48.04885'),('-c.rm',str(rm)),('-out.add','_r'),('-out.max','30'),('-sort','_r')],timeout=120,tries=1,bad=err)
        if b is None: print(n,part,'NO ANSWER',flush=True); continue
        t=b.decode('utf8','replace'); o={q:'not in the answer' for q in part}
        for blk in re.split(r'(?m)^#Name:\s*',t)[1:]:
            nm=blk.split(None,1)[0]; q=next((q for q in part if nm==q or nm.startswith(q+'/')),None); d=[float(x) for x in re.findall(r'(?m)^\s*(\d+\.\d+)\t',blk)]
            if q and nm!=q: o[q]=('' if o[q]=='not in the answer' else o[q]+'; ')+f'{nm[len(q):]}: {len(d)}'+(f' (nearest {min(d):.2f})' if d else '')
        print(f'{n} within {rm} arcmin',o,flush=True)
# is a list empty everywhere in this copy? asked once at places where the survey surely looked: GALEX, UVOT, XMM-OM, XMM, Chandra (COSMOS field), VPHAS (plane)
for q,c,rm in (('II/335 II/312 II/339 II/378 IX/69 IX/70 IX/58','150.1+2.2','20'),('II/341','265.0-28.0','5')):
    b=get(N['VZ'],f'vz/control3_{q[:6].replace("/","_")}.tsv',[('-source',q),('-c',c),('-c.rm',rm),('-out.add','_r'),('-out.max','10')],timeout=120,tries=1,bad=err)
    if b: print('elsewhere',c,{x.split(None,1)[0]:len(re.findall(r'(?m)^\s*(\d+\.\d+)\t',x)) for x in re.split(r'(?m)^#Name:\s*',b.decode('utf8','replace'))[1:] if x.split(None,1)[0].count('/')==2},flush=True)
