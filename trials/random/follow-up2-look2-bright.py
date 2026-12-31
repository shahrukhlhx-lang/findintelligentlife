# A4: is star 3 of look 2 bright enough for two? distance from the parallax, colours against the table of single main-sequence stars of E. Mamajek, for every amount of dust
import runpy,pathlib,numpy as np; N=runpy.run_path(str(pathlib.Path(__file__).with_name('follow-up2-net.py'))); get=N['get']
b=get('https://www.pas.rochester.edu/~emamajek/EEM_dwarf_UBVIJHK_colors_Teff.txt','mamajek.txt'); t=b.decode('latin1').splitlines(); h=next(l for l in t if l.startswith('#SpT')).split(); L=[l.split() for l in t if l and not l.startswith('#') and len(l.split())==len(h)]
c=lambda n:np.array([float(l[h.index(n)].rstrip(':')) if l[h.index(n)].replace('.','').replace('-','').rstrip(':').isdigit() else np.nan for l in L]); print(h)
T,col,MG,MK,gg=c('Teff'),c('Bp-Rp'),c('M_G'),c('M_Ks'),c('G-Rp'); mass=c('Msun'); k=np.isfinite(T+col+MG+MK)&(T>3000)&(T<7500); T,col,MG,MK,mass=[x[k][np.argsort(col[k])] for x in(T,col,MG,MK,mass)]
d=get(N['IRSA'].split('/TAP')[0]+'/cgi-bin/DUST/nph-dust','dust_look2.xml',dict(locstr='43.6029 36.8483 equ j2000',regSize='2.0')); import re; s=re.findall(r'<meanValueSandF>\s*([\d.]+)|<refPixelValueSandF>\s*([\d.]+)',(d or b'').decode()); print('dust of the whole line of sight, E(B-V) S&F:',s[:2])
p,pe=3.8754,.0262; G,BR,K=12.914,1.4264,10.387; mu=-5*np.log10(p/100); print('distance pc',1000/p,'+-',1000*pe/p**2,'M_G',G-mu,'M_Ks',K-mu,'error',2.17*pe/p)
for E in (0,.05,.1,.15,.2,.25,.2867,.35):
    c0=BR-1.34*E; g=G-mu-2.6*E; k_=K-mu-.31*E; e=[np.interp(c0,col,x) for x in(T,MG,MK,mass)]; print(f'E(B-V) {E:.2f}: temperature {e[0]:.0f}, too bright in G by {e[1]-g:.2f}, in Ks by {e[2]-k_:.2f}; G-Ks {G-K-2.29*E:.2f} single star {e[1]-e[2]:.2f}; mass of one {e[3]:.2f}')
