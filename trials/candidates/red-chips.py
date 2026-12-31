# R1: whole chips from the Legacy Surveys viewer, read only as far as the row of the star (the picture is packed line by line, so the connection is closed early)
import runpy,pathlib,urllib.request,hashlib,zlib,time; X=runpy.run_path(str(pathlib.Path(__file__).with_name('red-net.py'))); R=X['R']; log=X['N']['log'].__globals__['log']; now=X['N']['now']
(R/'chips').mkdir(exist_ok=True)
for n,rows in (('755442-N6',90),('664478-N6',90),('754808-N6',3150),('338300-N1',1450)):
    for k in ('image','dq'):
        p=R/'chips'/f'{k}-{n}.gz'; u=f'https://www.legacysurvey.org/viewer/{k}-data/ls-dr10/decam-{n}'
        if p.exists(): continue
        if X['total']()>97e6: print('limit'); break
        t=now(); D=zlib.decompressobj(31); got=0; b=b''; need=60000+rows*2048*4 if k=='image' else 1e12
        try:
            r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'python-urllib'}),timeout=120)
            while got<need and len(b)<25e6:
                c=r.read(65536)
                if not c: break
                b+=c; got+=len(D.decompress(c))
            r.close(); p.write_bytes(b); log(t,u,'null',200,len(b),hashlib.sha256(b).hexdigest(),str(p.relative_to(X['H'])),f'read up to row {rows}' if k=='image' else ''); print(n,k,len(b),got)
        except Exception as e: log(t,u,'null','none',0,'','',repr(e)[:150]); print(n,k,e)
        time.sleep(2)
