from math import *
from statistics import median,mean,stdev
import glob,struct,zlib,csv
def read(f):
 b=open(f,'rb').read();h={}
 for i in range(0,len(b),80):
  s=b[i:i+80].decode()
  if s.startswith('END '):break
  if s[8]!='=':continue
  v=s[10:].split('/')[0].strip()
  try:v=float(v)
  except:v=v.strip("' ")
  h[s[:8].strip()]=v
 w,l=map(int,(h['NAXIS1'],h['NAXIS2']))
 data=struct.unpack_from('>'+str(l*w)+'f',b,(i//2880+1)*2880)
 a=[v for v in data if isfinite(v)]
 m=median(a);sig=1.4826*median(abs(x-m) for x in a)
 return h,w,l,data,m,sig
files=sorted(glob.glob('*.fits'))
frames=list(map(read,files))
def png(name,rows):
 def chunk(k,v):return struct.pack('>I',len(v))+k+v+struct.pack('>I',zlib.crc32(k+v))
 open(name,'wb').write(b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR',struct.pack('>2I5B',len(rows[0]),len(rows),8,0,0,0,0))+chunk(b'IDAT',zlib.compress(b''.join(b'\0'+bytes(row) for row in rows)))+chunk(b'IEND',b''))
if __name__=='__main__':
 rows=[bytearray(8*96) for i in range(11*96)]
 for n,(h,w,l,d,m,s) in enumerate(frames):
  print(n,files[n][4:28],w,l,h['CRPIX1'],h['CRPIX2'],round(m,1),round(s,1),round(max(d)),sum(v>m+5*s for v in d))
  for j,v in enumerate(d):
   rows[n//8*96+j//w][n%8*96+j%w]=min(255,max(0,int(65+45*asinh((v-m)/s)))) if isfinite(v) else 0
 png('contact.png',rows)
