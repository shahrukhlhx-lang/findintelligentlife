# step 1: named lists at the VizieR copy in South Africa, 5 arcsec round the place of 2016 (motion since 1980: 0.5 arcsec), all columns. A question of all catalogues together got no answer in 9 minutes.
import runpy,pathlib,re,sys; N=runpy.run_path(str(pathlib.Path(__file__).with_name('blue-net.py'))); get=N['get']
G={'positions and motions':'I/284 I/297 I/305 I/353 I/317 I/319 I/320 I/322A I/339 I/340 I/327 I/324','gaia':'I/345 I/347 I/350 I/352 I/355 I/356 I/357 I/358 I/360 I/354 I/349',
'white dwarfs':'J/MNRAS/508/3877 J/MNRAS/482/4570 J/A+A/682/A5 J/A+A/679/A127 J/MNRAS/480/4505 J/MNRAS/455/2295 B/wd J/A+A/699/A212 J/ApJ/977/70',
'hot subdwarfs':'J/A+A/662/A40 J/A+A/621/A38 J/A+A/635/A193 J/A+A/600/A50 J/A+A/686/A25 J/A+A/654/A107 J/A+A/708/A23 J/A+A/684/A118',
'fast stars':'J/ApJ/866/121 J/MNRAS/490/157 J/ApJS/244/4 J/ApJ/868/25 J/A+A/620/A48 J/MNRAS/515/767 J/AJ/166/12 J/MNRAS/479/2789',
'gas-drawing pairs and variables':'B/cb B/gcvs B/vsx V/123A J/A+A/674/A14 J/A+A/674/A13 II/366 J/AJ/156/241 J/MNRAS/503/3975 J/A+A/677/A137 J/MNRAS/527/11719',
'ultraviolet and X-rays':'II/335 II/312 II/339 II/378 II/370 II/340 II/356 II/375 IX/69 IX/68 IX/70 IX/59 IX/57 IX/58 IX/43 IX/67 IX/65 IX/47 J/A+A/682/A34 J/A+A/480/611',
'light':'II/246 II/311 II/328 II/349 II/358 II/379 II/367 II/376 II/348 II/341 II/371 II/359 II/363 II/365 IV/38 IV/39 II/319 II/368',
'spectra':'J/AJ/160/83 III/279 III/283 III/284 III/286 V/164 V/149 III/290 V/154 B/eso'}
if __name__=='__main__':
    for n,s in G.items():
        L=s.split(); name=n.replace(' ','_')
        b=get(N['VZ'],f'vz/{name}.tsv',[('-source',' '.join(L)),('-c','265.41683-48.04885'),('-c.rs','5'),('-out.all','1'),('-out.max','20'),('-out.add','_r')],timeout=170,tries=2)
        if b is None: print('##',n,'NO ANSWER',flush=True); continue
        T=b.decode('utf8','replace'); known=sorted(set(re.findall(r'(?m)^#(?:RESOURCE|Name:?)\s*=?\s*(\S+)',T))); print('##',n,'asked',len(L),'lists; bytes',len(b),flush=True)
        for blk in re.split(r'(?m)^#Table\s',T)[1:]:
            K=blk.split('\n'); D=[x for x in K[1:] if x and not x.startswith('#')]
            if len(D)>3:
                h=D[0].split('\t'); 
                for x in D[3:]: d=dict((a.strip(),c.strip()) for a,c in zip(h,x.split('\t')) if c.strip()); print('   ',K[0].split(':')[0],K[0].split('\t')[-1][:60],str(d)[:420])
