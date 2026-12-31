#!/bin/bash
# img.sh ra dec fov_arcsec out.png hips... : side by side pictures from CDS
r=$1; d=$2; f=$(python3 -c "print($3/3600)"); o=$4; shift 4; i=0; L=""
for h in "$@"; do curl -sS -m 90 -G -o $o.$i.jpg https://alasky.cds.unistra.fr/hips-image-services/hips2fits --data-urlencode "hips=$h" -d "width=400&height=400&projection=TAN&coordsys=icrs&format=jpg" -d "ra=$r&dec=$d&fov=$f"; L="$L $o.$i.jpg"; i=$((i+1)); done
./data/random/env/bin/python - $o $L <<'P'
import sys; from PIL import Image
a=[]
for p in sys.argv[2:]:
    try: a.append(Image.open(p).convert('RGB'))
    except Exception as e: print(p,'no image'); a.append(Image.new('RGB',(400,400)))
w=Image.new('RGB',(405*len(a),400),'red'); [w.paste(x,(405*i,0)) for i,x in enumerate(a)]; w.save(sys.argv[1])
P
