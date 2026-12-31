from data import *
def scan(j):
 return sorted([(float(l),int(i),float(r),float(x),float(y),int(k),int(m),float(f),int(q)) for l,jj,q,i,r,x,y,k,m,f in map(str.split,open('eswm'[j]+'.scan'))])
N=[sum(int(l.split()[2]) for l in open(j+'.n')) for j in 'es']
import os
nbroad=sum(int(l.split()[2]) for l in open('m.n')) if os.path.exists('m.n') else 0
T=2*N[0]+N[1]+nbroad
def peaks(A,cut,scale=1):
 out=[]
 for z in A:
  l,i,r,x,y,*_=z
  if l>cut:break
  if all(hypot(x-b[3],y-b[4])>max(b[2],r)*scale for b in out):out.append(z)
 return out
def show(A,j=0):
 for l,i,r,x,y,k,m,f,q in A:
  print('%7.2f %d %4.2f %6.2f %6.2f %4d %6.1f %8.4f %8.4f %d'%(l,i,r,x,y,k,m*f,*sky(x,y,j),q))
if __name__=='__main__':
 print(N,T,log10(.05/T))
 for j in [0,1]:
  A=scan(j)
  for a,b in [(0,1),(1,3),(3,20)]:
   print(a);show(peaks([z for z in A if a<z[2]<b],-5)[:40],j)
