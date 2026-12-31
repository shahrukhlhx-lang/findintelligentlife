# h_eye.py : eye.csv, one line for each place looked at (rings, places by eye, 30 random)
import csv
D={'ring 1':('chance circle','stars and galaxies of different kinds and brightness, a small galaxy group on its west side'),'ring 2':('chance circle','stars and galaxies of different kinds'),'galaxy with outer arc':('galaxy','bright middle, a faint arc round the west side, about 17 arcsec out'),'spiral':('galaxy','spiral with two arms'),'galaxy group':('galaxies','five or six galaxies of one colour close together'),'dark square':('missing data','only one colour has data inside'),'dark spot':('sharp diamond','edges straight, only in colour i'),'row of 3 blobs':('stars','not a row when seen larger'),'galaxy':('galaxy','spiral, face on'),'square of noise':('noisier data','square with fewer exposures'),'coloured shell stars':('overexposed star','green ring is the blur of a deeper exposure in one colour'),'short line':('streak','one colour, ends at a small dot')}
R={1:('galaxy','blue, irregular, crooked'),18:('galaxy','same blue galaxy as random 1'),15:('streak of bright star','at the lower edge'),19:('noisier data','edge of the noise square'),3:('ordinary','ray of a bright star'),14:('ordinary','overexposed star')}
L=list(csv.DictReader(open('zoom_places.csv'))); W=csv.writer(open('eye.csv','w')); W.writerow('what ra dec class reason'.split())
for r in L:
    n=r['what']; W.writerow([n,r['ra'],r['dec'],*(D[n] if n in D else R.get(int(n.split()[1]),('ordinary','stars and small galaxies')))])
print(len(L),'places')
