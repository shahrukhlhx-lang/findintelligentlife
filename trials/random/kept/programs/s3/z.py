import numpy as np; from astropy.wcs import WCS; from PIL import Image
w=WCS(naxis=2); N=3600; w.wcs.crpix=[N/2,N/2]; w.wcs.cdelt=[-1/3600,1/3600]; w.wcs.crval=[211.9296,-46.6585]; w.wcs.ctype=['RA---TAN','DEC--TAN']
A=np.load('s3/a.npy'); P=dict(streak=(1410,1175),cloud=(340,240),pink=(1378,1580),tadpole=(1090,1888),fibre=(3180,290)); rows=[]
for k,(x,y) in P.items():
    print(k,w.all_pix2world([[x,N-1-y]],0)); h=90; y2=N-1-y; r=[Image.fromarray((np.clip(A[c][y2-h:y2+h,x-h:x+h][::-1].astype('f4'),0,1)*255).astype('u1')).resize((400,400)) for c in(1,2,0)]
    o=Image.new('L',(1210,400),255); [o.paste(q,(405*i,0)) for i,q in enumerate(r)]; rows.append(o)
W=Image.new('L',(1210,405*len(rows)),255); [W.paste(o,(0,405*i)) for i,o in enumerate(rows)]; W.save('s3/z.png')
