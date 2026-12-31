# hips.py <shot> <ra> <dec> <hips> <name> [points] [fov deg] : one picture of the field from CDS hips2fits, north up, exact flat (TAN) sky coordinates. Used because the Pan-STARRS cells are turned a little and leave gaps
import sys,math; from lib import *; from PIL import Image; Image.MAX_IMAGE_PIXELS=None
def field(n,R,D,h,name,N=2880,fov=.4): 
    f=get(n,'https://alasky.cds.unistra.fr/hips-image-services/hips2fits',f'{name}.jpg',dict(hips=h,width=N,height=N,projection='TAN',coordsys='icrs',format='jpg',ra=R,dec=D,fov=fov),release=h,timeout=200); return f and Image.open(f).convert('RGB')
def xy(R,D,r,d,N=2880,fov=.4):
    a,b,a0,b0=map(math.radians,(r,d,R,D)); c=math.sin(b0)*math.sin(b)+math.cos(b0)*math.cos(b)*math.cos(a-a0)
    x=math.cos(b)*math.sin(a-a0)/c; y=(math.cos(b0)*math.sin(b)-math.sin(b0)*math.cos(b)*math.cos(a-a0))/c; k=N/2/math.tan(math.radians(fov/2)); return N/2-k*x,N/2-k*y
if __name__=='__main__':
    n,R,D,h,name=sys.argv[1:6]; N=int(sys.argv[6]) if len(sys.argv)>6 else 2880; v=float(sys.argv[7]) if len(sys.argv)>7 else .4; im=field(n,float(R),float(D),h,name,N,v); print(im and im.size)
