# b_files.py : which DR4 light-curve files hold the circle? HEALPix number of the place -> source_id -> region name; sizes from epsizes.txt (file list of the public DR4 store)
import math,re,pathlib,sys
H=pathlib.Path(__file__).parent; R,D=285.9258,-12.3291
def nest(ra,dec,order=12): # HEALPix nested index, standard formulas (Gorski 2005)
    n=1<<order; z=math.sin(math.radians(dec)); tt=(ra%360)/90
    if abs(z)<=2/3:
        a=n*(.5+tt); b=n*z*.75; jp=int(a-b); jm=int(a+b); fp=jp>>order; fm=jm>>order
        f=(fp&3)|4 if fp==fm else ((fp&3) if fp<fm else (fm&3)+8); x=jm&(n-1); y=n-(jp&(n-1))-1
    else:
        nt=min(3,int(tt)); tp=tt-nt; tm=n*math.sqrt(3*(1-abs(z))); jp=min(int(tp*tm),n-1); jm=min(int((1-tp)*tm),n-1)
        if z>=0: f,x,y=nt,n-jm-1,n-jp-1
        else: f,x,y=nt+8,jp,jm
    s=0
    for i in range(order): s|=((x>>i)&1)<<(2*i)|((y>>i)&1)<<(2*i+1)
    return f*n*n+s
def region(p): return '%X'%(p>>24)+''.join(str((p>>(22-2*i))&3) for i in range(12))
if __name__=='__main__':
    P=set()
    for i in range(-40,41):
        for j in range(-40,41):
            if math.hypot(i,j)<=41: P.add(nest(R+i*.005/math.cos(math.radians(D)),D+j*.005))
    q={region(p) for p in P}; o={}
    for l in open(H/'epsizes.txt'):
        k,n=l.split('\t'); r=re.search('region=([^/]*)',k)[1]
        if any(x.startswith(r) for x in q): o[k[2:]]=int(n)
    print(len(P),'pixels',min(P),max(P)); [print(k,n/1e6,'MB') for k,n in o.items()]
