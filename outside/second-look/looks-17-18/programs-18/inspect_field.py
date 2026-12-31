from survey import *
for x,y in [(978,987),(1203,1418),(21,27),(365,954),(176,126),(540,1200),(340,1060),(957,489),(1309,150)]:
 print(x,y,sky(x,y))
 for a in ([A[4]] if x!=978 else A):
    for j in range(y+4,y-5,-1): print(' '.join('%4.0f'%(100*a[j*W+i]) for i in range(x-5,x+6)))
 print([round(a[y*W+x],3) for a in A])
