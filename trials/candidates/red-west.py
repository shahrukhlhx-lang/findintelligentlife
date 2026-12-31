# which known single red dwarfs (West 2011) stand in the kept spectrum pages: Gaia DR4 numbers by place
import runpy,pathlib,pickle,numpy as np; D=pathlib.Path(__file__).resolve().parent; X=runpy.run_path(str(D/'red-net.py')); A=pickle.load(open(X['H']/'xp_pages.pkl','rb')); s=set().union(*[set(v[1]) for v in A.values()]); O=[]
for n in('P1','P2','P3','P4','P5','P6'):
    a=X['viz'](f'west_{n}.tsv',[]) or []; c=[m for _,m in a]
    if not c: print(n,'none'); continue
    if n not in A: continue
    I=[i for i in A[n][1]]; g=X['tap'](X['ESA'],f'gaia4_page_{n}.csv',f'SELECT source_id,ra,dec,phot_g_mean_mag,bp_rp FROM gaiadr4.gaia_source WHERE source_id BETWEEN {min(I)} AND {max(I)} AND bp_rp>1.7 AND phot_g_mean_mag<20.1',timeout=110) or []
    P=np.array([(float(m['RAJ2000']),float(m['DEJ2000'])) for m in c]); g=[m for m in g if (np.hypot((P[:,0]-float(m['ra']))*np.cos(np.radians(float(m['dec']))),P[:,1]-float(m['dec']))*3600).min()<1.5]; h=[m for m in g if int(m['source_id']) in s]; print(n,len(c),'listed',len(g),'in Gaia',len(h),'in the pages'); O+=h
pickle.dump(O,open(X['H']/'west_in_pages.pkl','wb')); print([(m['phot_g_mean_mag'][:5],m['bp_rp'][:4]) for m in O]); print(X['total']()/1e6)
