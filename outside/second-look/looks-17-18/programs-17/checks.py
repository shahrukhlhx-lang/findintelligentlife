"""Detector-coordinate and off-centre checks for results.py."""
from results import *
for n in [8,11]:
 h,w,s,m,a=data(n)
 p=[a(round(x-1536.5+h['CRPIX1']),round(y-1540.5+h['CRPIX2'])) for x in range(756,791) for y in range(1843,1847)]
 print(n,'fixed pixels excess DN/pix, error, sky, bias and flat',mean(p),s*sqrt(1/len(p)+1/(16*w)),m,h['CIDBIAS'],h['CIDHIFLT'])
# Same detector footprint? Check coverage of both median and extreme positions.
for n in range(48,len(files)):
 h,w,l,*rest=frames[n]
 if h['FIELDID']!=664:continue
 x,y=position(h,1,1)[:2]
 print(n,x,x+w-1,y,y+l-1,x<=773<x+w and y<=1871<y+l)
# Test all rows for horizontal excess with stars masked and 6-sigma clipping.
for n,(h,w,l,d,m,s) in enumerate(frames):
 v=[]
 for j in range(l):
  a=[(t-m)/s for i,t in enumerate(d[j*w:j*w+w]) if hypot(i+1-49,j+1-22)>15 and hypot(i+1-9,j+1-72)>12 and isfinite(t)]
  v.append(sum(min(6,max(-6,x)) for x in a)/sqrt(len(a)))
 ys=[j+1 for j,t in enumerate(v) if t>6]
 if ys:print(n,ys)
