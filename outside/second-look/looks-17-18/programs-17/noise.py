from results import *
def variances(n):
 h,w,s,m,a=data(n)
 r=measure(n)
 xs=range(round(r['x'])-9,round(r['x'])+11)
 ys=range(r['ymin'],r['ymax']+1)
 def val(rows):
  z=[(a(x-1,y)+a(x+1,y)-2*a(x,y))**2/6 for x in xs for y in rows]
  return mean(z),len(z)
 v,k=val(ys);b,_=val([*range(33,40),*range(52,59)])
 f=mean(a(x,y) for x in xs for y in ys)/h['GAIN']
 return k,v,b,f
if __name__=='__main__':
 q=[]
 for n in range(48):
  if search(n)[0]<15:continue
  k,v,b,f=variances(n)
  print(n,k,round(v,2),round(b,2),round(f,2),round(v/b,3),round((b+f)/b,3))
  q.append((k,v,b,f))
 print(sum(k for k,v,b,f in q),sum(k*v/b for k,v,b,f in q),sum(k*(b+f)/b for k,v,b,f in q))
