# ps1tiles.py <shot> <ra> <dec> [filters, default yig] : Pan-STARRS DR1 stack pictures, 0.4 x 0.4 deg, four tiles of 1440 points of 0.5 arcsec, colour; pos() and cut() for others
import sys,math; from lib import *; from PIL import Image
S=.5; N=1440
def names(n,R,D,i,j,flt='grizy'):
    d=D+(.5-i)*N*S/3600; r=R-(j-.5)*N*S/3600/math.cos(math.radians(d))
    f=get(n,'https://ps1images.stsci.edu/cgi-bin/ps1filenames.py',f'ps1names_{i}{j}.txt',dict(ra='%.5f'%r,dec='%.5f'%d,filters=flt),release='Pan-STARRS DR1 stacks'); L=[l.split() for l in f.read_text().splitlines()]; h=L[0]
    return r,d,{l[h.index('filter')]:l[h.index('filename')] for l in L[1:]}
def tiles(n,R,D,b='yig'):
    big=Image.new('RGB',(2*N,2*N))
    for i in range(2):
        for j in range(2):
            r,d,F=names(n,R,D,i,j)
            p=dict(ra='%.5f'%r,dec='%.5f'%d,size=2*N,output_size=N,format='jpg',autoscale=99.6); p.update(dict(red=F[b[0]],green=F[b[1]],blue=F[b[2]]) if len(b)==3 else dict(red=F[b]))
            f=get(n,'https://ps1images.stsci.edu/cgi-bin/fitscut.cgi',f'ps1_{b}_{i}{j}.jpg',p,release='Pan-STARRS DR1 stacks'); 
            if f: big.paste(Image.open(f).convert('RGB'),(j*N,i*N))
    big.save(W/f's{n}/ps1_{b}.png'); return big
def xy(R,D,r,d): # place -> picture point in the big picture (each tile has its own centre)
    i=0 if d>D else 1; dc=D+(.5-i)*N*S/3600; q=(R-r)*math.cos(math.radians(dc)); j=0 if q<0 else 1
    rc=R-(j-.5)*N*S/3600/math.cos(math.radians(dc)); a,b,a0,b0=map(math.radians,(r,d,rc,dc))
    c=math.sin(b0)*math.sin(b)+math.cos(b0)*math.cos(b)*math.cos(a-a0); x=math.cos(b)*math.sin(a-a0)/c; y=(math.cos(b0)*math.sin(b)-math.sin(b0)*math.cos(b)*math.cos(a-a0))/c
    return j*N+N/2-math.degrees(x)*3600/S, i*N+N/2-math.degrees(y)*3600/S
if __name__=='__main__': tiles(sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),*(sys.argv[4:5]))
