# Gaia DR4 file store: which tables are there; then the lines of A and B with all stars of the same block (only named columns)
import runpy,pathlib,re,sys,pickle,numpy as np
D=pathlib.Path(__file__).resolve().parent; N=runpy.run_path(str(D/'slow-net.py')); get,H,S=N['get'],N['H'],N['S']; G=runpy.run_path(str(D.parent/'random/follow-up-gaia-store.py')); G['find'].__globals__['get']=get; G['F'].read.__globals__['get']=get
B='https://gaia-dr4.eu-1.cdn77-storage.com/'
def ls(p): b=get(B,'store/ls_'+p.replace('/','_')+'.xml',{'list-type':'2','max-keys':'1000','delimiter':'/','prefix':f'Gaia/gdr4/{p}'}) or b''; return re.findall(r'<Prefix>Gaia/gdr4/([^<]+)</Prefix>',b.decode())
if __name__=='__main__':
    if len(sys.argv)==1:
        for a in ls(''): 
            if a: print(a,[x[len(a):-1] for x in ls(a) if x!=a])
    else:
        prod=sys.argv[1]; want=sys.argv[3].split(',') if len(sys.argv)>3 else None
        for s in sys.argv[2]:
            r=G['find'](prod,int(S[s]['sid']))
            if not r: print(s,prod,'none, files',len(G['files'](prod,int(S[s]['sid'])))); continue
            (k,n),f,g,C=r; R=f.metadata.row_group(g); z={c:R.column(j).total_compressed_size/1e6 for j,c in enumerate(C)}; print(s,k[-50:],'rows',R.num_rows,'MB',round(sum(z.values()),1))
            if not want: print(C); continue
            use=[c for c in C if c in want]; print('   ',sum(z[c] for c in use),'MB',[c for c in want if c not in C]); 
            if sum(z[c] for c in use)>11: continue
            t=f.read_row_group(g,columns=use,use_threads=False); d={c:t[c].to_numpy() for c in t.column_names}; pickle.dump(d,open(H/f"store_{prod.split('/')[-1]}_{s}.pkl",'wb')); i=np.flatnonzero(d['source_id']==int(S[s]['sid'])); print('   ',{c:v[i[0]] for c,v in d.items()} if len(i) else 'star not in block')
