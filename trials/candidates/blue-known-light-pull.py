# DECaPS light of the known stars (Data Lab), one question for up to 60 places
import runpy,pathlib,sys,numpy as np; from astropy.coordinates import SkyCoord; N=runpy.run_path(str(pathlib.Path(__file__).with_name('blue-net.py'))); viz,tap,DL=N['viz'],N['tap'],N['DL']
def go(name,rows,ra,de,n0=0):
    c=SkyCoord([float(x[ra]) for x in rows],[float(x[de]) for x in rows],unit='deg'); g=c.galactic; m=np.flatnonzero((abs(g.b.deg)<9.9)&(c.dec.deg<-31)&(g.l.deg>241)); print(name,len(rows),'in the DECaPS field',len(m))
    for k in range(0,min(len(m),90),15):
        q=' OR '.join(f"(ra BETWEEN {c.ra.deg[i]-.0006:.5f} AND {c.ra.deg[i]+.0006:.5f} AND dec BETWEEN {c.dec.deg[i]-.0004:.5f} AND {c.dec.deg[i]+.0004:.5f})" for i in m[k:k+15])
        a=tap(DL,f'known_{name}_{k//15}.csv','SELECT ra,dec,'+','.join(f'median_mag_{b},nmag_ok_{b},err_{b},mean_{b},fracflux_avg_{b}' for b in 'grizy')+f' FROM decaps_dr2.object WHERE {q}',timeout=170); print(k,a and len(a),flush=True)
        if a is None: break
if __name__=='__main__':
    go('sd',[x for _,x in viz('known_sd_south.tsv',{})],'RAJ2000','DEJ2000')
    # white dwarfs: known by parallax and catalogue temperature (few have spectra in this strip; change from the plan, which asked for spectra). 45 drawn by seed 28 of those with parallax above 10 errors, chance above 0.9, G 16.5 to 18.6
    w=[x for _,x in viz('known_wd_plane2.tsv',{}) if float(x['Plx'])>10*float(x['e_Plx']) and float(x['Pwd'])>.9 and float(x['Gmag'])>16.5]; r=np.random.default_rng(28).permutation(len(w))
    w=[w[i] for i in r]; go('wd',w[:60],'RA_ICRS','DE_ICRS')
