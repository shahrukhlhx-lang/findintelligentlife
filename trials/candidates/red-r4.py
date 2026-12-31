# R4: SkyMapper at the place, lists by name, fit of red dwarf + white dwarf as for R3
import runpy,pathlib,numpy as np; D=pathlib.Path(__file__).resolve().parent; X=runpy.run_path(str(D/'red-net.py')); L=runpy.run_path(str(D/'red-lists2.py'),run_name='x') if 0 else None
a=X['tap']('https://api.skymapper.nci.org.au/public/tap/sync','smss_R4.csv',"SELECT raj2000,dej2000,g_psf,e_g_psf,r_psf,e_r_psf,i_psf,e_i_psf,z_psf,e_z_psf,g_ngood FROM dr4.master WHERE 1=CONTAINS(POINT('ICRS',raj2000,dej2000),CIRCLE('ICRS',296.63567,-56.41587,0.0015))",timeout=100); print('SkyMapper',a)
src=(D/'red-lists2.py').read_text(); G=eval(src[src.index('G={')+2:src.index("for w,(r,d)")])
for k,(s,rad) in G.items():
    a=X['viz'](f'{k}_R4.tsv',[('-source',s),('-c','296.635670-56.415870'),('-c.rs',str(rad)),('-out.all','1'),('-out.max','10')],timeout=110); print('##',k,None if a is None else len(a))
    for t,m in a or []: print('  ',t,{x:v for x,v in m.items() if x in('_r','Jpmag','e_Jpmag','Hpmag','Kspmag','e_Kspmag','W1mproPM','W2mproPM','e_W2mproPM','W1mag','W2mag','Jmag','Kmag')})
