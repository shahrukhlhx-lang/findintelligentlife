# tinyhead.py <shot> <ra> <dec> : a 20-point FITS cutout per tile, only for its sky coordinates (each Pan-STARRS cell is turned a little)
import sys; from ps1tiles import *; from astropy.io import fits
n,R,D=sys.argv[1],float(sys.argv[2]),float(sys.argv[3])
for i in range(2):
    for j in range(2):
        r,d,F=names(n,R,D,i,j); f=get(n,'https://ps1images.stsci.edu/cgi-bin/fitscut.cgi',f'ps1head_{i}{j}.fits',dict(ra='%.5f'%r,dec='%.5f'%d,size=20,format='fits',red=F['i']),release='Pan-STARRS DR1 stacks'); h=fits.getheader(f); print(i,j,F['i'],{k:h[k] for k in h if k[:2] in('CR','CD','PC','CT','NA')})
im=Image.open(W/f's{n}/ps1_yig.png'); im.resize((1000,1000)).save(W/f's{n}/ps1_small.png')
