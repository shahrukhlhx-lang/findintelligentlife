"""Run with Python 3 in the folder holding A.csv and B.csv."""
import csv
from statistics import median
from math import exp, hypot, log10
from bisect import bisect_left, bisect_right

def rows(name):
    with open(name + '.csv') as f:
        data = csv.reader(f)
        next(data)
        return [(key, *map(float, row)) for key, *row in data]

A, B = rows('A'), rows('B')
print('Counts', len(A),len(B))
seq = sorted((round(x*1000),y,i) for i,x,y in A)
cs = [x for x,y,i in seq]

def peers(c, w, omit=None):
    return [y for x,y,i in seq[bisect_left(cs,c-w):bisect_right(cs,c+w)] if i != omit]

def bright(w):
    results=[]
    for c,y,i in seq:
        other=peers(c,w,i)
        if len(other)<50:
            continue
        m=median(other)
        scale=1.4826*median(abs(v-m) for v in other)
        results.append(((m-y)/scale,m-y,i,c/1000,y,m,scale,len(other)))
    return sorted(results,reverse=True)

for w in [50,100]:
    ranking=bright(w)
    print(w,len(ranking),ranking[:2],max(ranking,key=lambda a:a[1]),min(ranking,key=lambda a:a[1]))
print('Reddest',seq[-2:])
print('Faint tail',sum(y>20 for _,x,y in A))
for c in (1550,5000):
    print(c,median(peers(c,50)))
for z,dm,i,c,y,m,s,n in bright(50):
    if i in ('A3311','A1483','A577','A5861'):
        print(i,'flux ratio',10**(.4*dm),'reported/true parallax',10**(-.2*dm),
              'dust residual',median(peers(1550,50))+2*(c-1.55)-y)

def locus(width):
    line=[]
    for t in range(-1000,5500,100):
        pairs=[(x,y) for i,g,x,e,y,d in B if abs(round(1000*(x+y))-t)<=width]
        if len(pairs)>=5:
            line.append(tuple(map(median,zip(*pairs))))
    return line

def score(row,line,width):
    i,g,x,e,y,d=row
    def segment(a,b,c,f):
        u,v=c-a,f-b
        t=min(1,max(0,((x-a)*u+(y-b)*v)/(u*u+v*v))) if u or v else 0
        return hypot(x-a-t*u,y-b-t*v)
    dist=min(segment(*p,*q) for p,q in zip(line,line[1:]))
    return dist/hypot(width,e,d),i,dist,x,y,e,d

for w in [100,150]:
    line=locus(w)
    for floor in [.05,.04]:
        top=sorted((score(row,line,floor) for row in B),reverse=True)[:6]
        print(w,floor,*top,sep='\n')
line=locus(100)
top=sorted((score(row,line,.05) for row in B),reverse=True)[:5]
print('Blue end',sorted((x+y,i) for i,g,x,e,y,d in B)[:2])
print('Uniform pairs',len(B)*(len(B)-1)/2/720**2)
for z,i,dist,x,y,e,d in top:
    print(i,'ideal Gaussian bound',len(B)*exp(-z*z/2))
    if i=='B110':
        continue
    comparisons=[a for j,g,a,c,b,f in B if abs(round(1000*(a+b-x-y)))<=100 and j!=i and max(c,f)<.06]
    print('r offset',median(comparisons)-x,'n',len(comparisons))
    def mix(u,v):
        h,k=-.321,-.607
        f=(10**(-.4*x)-10**(-.4*u))/(10**(-.4*h)-10**(-.4*u))
        pred=2.5*log10(f*10**(.4*k)+(1-f)*10**(.4*v))
        return abs(pred-y),f,u,v,pred
    print('residual, fraction, template, prediction',min(mix(u,v) for u,v in line if u>x))
print('Smallest distance in combined catalogue errors',
      min(dist/hypot(e,d) for _,i,dist,x,y,e,d in top))
print('Gaussian noise only, union bound at 9',len(B)*exp(-9**2/2))
