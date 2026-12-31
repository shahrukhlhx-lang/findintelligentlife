"""After census.py run python3 target.py. The survey limits are inputs from the question."""
from census import *
def rows(name):
    with open(name+'.csv') as f: return list(csv.DictReader(f))
cat=rows('catalog')
target=min(cat,key=lambda r:hypot((float(r['RA_deg'])-253.2044)*.851,float(r['Dec_deg'])+31.667))
src=[r for r in rows('measurements') if r['id']==target['id']]
def nums(field): return [float(r[field]) for r in src]
p=nums('peak')[:4]
e=nums('error')[:4]
S=mean(p)
stat=hypot(*nums('sigma')[:4])/4
print('sample mean, errors (independent vs shared gains)',S,hypot(*e)/4,hypot(stat,.15*S))
print('constant test',consttest(p,e),'shared calibration test',consttest(p,nums('sigma')[:4]))
print('fitted peaks constant test',consttest(nums('fit_peak')[:4],[hypot(.15*u,n) for u,n in zip(nums('fit_peak')[:4],nums('sigma')[:4])]))
x,y=nums('fit_x')[-1],nums('fit_y')[-1]
print('WCS for stack pixel each header',[sky(x,y,h) for h in H])
print('separation in arcsec to each brighter peak, ratio to its peak, reflected position in image?')
for r in cat:
    if float(r['mean_pixel'])>float(target['mean_pixel']):
        u,v=int(r['x0']),int(r['y0'])
        print(r['id'],hypot(u-x,v-y),float(target['mean_pixel'])/float(r['mean_pixel']),0<=2*u-x<W and 0<=2*v-y<L)
print('parent maxima in mJy/beam if recorded',[1000*h.get('DATAMAX',nan) for h in H])
print('FWHM, PA per map',list(zip(nums('major'),nums('minor'),nums('PA'))))
print('Gaussian integrated estimates mJy',[prod(float(r[k]) for k in ('major','minor','fit_peak'))/prod(beam(h)[:2]) for h,r in zip(H,src)])
print('noise chance upper bound, Gaussian independent epochs, 9 pixels each within 1 of common position')
print(W*L*prod(9*.5*erfc(s/sqrt(2)) for s in nums('SN')[:4]))
print('expected positive 5sigma pixels in 5 Gaussian maps',5*W*L*.5*erfc(5/sqrt(2)))
# Censored data model. Integrate over the same positive 3 GHz normalization in all bands.
bands=[(.89,.27),(.94,.18),(1.37,.17),(1.66,.20)]
def Phi(z):return .5*erfc(-z/sqrt(2))
def miss(alpha,sdev,subset=bands):
    scale=[((f/3)**alpha)/n for f,n in subset]
    num=den=0.
    for i in range(-900,901):
        z=i/100
        norm=S+z*sdev
        if norm<=0:continue
        w=exp(-z*z/2)
        den+=w
        num+=w*prod(Phi(5-norm*c) for c in scale)
    return num/den
table('spectrum','GHz rms_mJy nominal_limit_mJy nominal_min_alpha flat_miss_sharedGain steep_prediction_mJy',
      [[f,n,5*n,log(5*n/S)/log(f/3),miss(0,hypot(stat,.15*S),[(f,n)]),S*(f/3)**(-.7)] for f,n in bands])
for sd in [hypot(*e)/4,hypot(stat,.15*S)]:
    print('sigma3',sd,'miss probabilities',[(a,miss(a,sd)) for a in (-.7,-.3,0,.2,.4,.5,1)])
    lo,hi=-2,2
    for i in range(30):
        mid=(lo+hi)/2
        if miss(mid,sd)<.05:lo=mid
        else:hi=mid
    print('predictive 5% crossing',mid)
print('strictly fixed pixel constancy',consttest(nums('forced')[:4],nums('forced_error')[:4]))
print('all four >7.6 at same site within one pixel, ideal Gaussian bound',
      W*L*(9*Phi(-7.6))**4)
print('brightest opposite-sign excursion in mean',min(A[-1]))
print('ideal RACS forced weighted mean rms',sum(n**-2 for f,n in bands)**(-.5))
for alpha in [0,.5,1]:
    print(alpha,'RACS weighted mean',S*sum((f/3)**alpha/n**2 for f,n in bands)/sum(n**-2 for f,n in bands),
          'VLASS 3.5/2.5 ratio',(3.5/2.5)**alpha)
