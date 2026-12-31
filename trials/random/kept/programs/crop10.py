import math; from PIL import Image,ImageDraw
b=Image.open('s10/big.png'); R,D,S,N=296.9342,-56.3008,.5,1440
P=[(296.7545,-56.352,240),(297.013,-56.175,160),(296.622,-56.2698,100),(296.62,-56.147,160),(297.0651,-56.355,120),(296.6135,-56.187,120)]
w=Image.new('RGB',(3*404,2*404),'red')
for n,(r,d,z) in enumerate(P):
    x=N-(r-R)*math.cos(math.radians(d))*3600/S; y=N-(d-D)*3600/S; h=z/S/2; c=b.crop((int(x-h),int(y-h),int(x+h),int(y+h))).resize((400,400)); ImageDraw.Draw(c).text((4,4),f'{r} {d} {z}"',fill='yellow'); w.paste(c,(n%3*404,n//3*404))
w.save('s10/crop.png')
