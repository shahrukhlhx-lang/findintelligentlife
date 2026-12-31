#!/bin/bash
# all.sh outdir fov "ra dec" ... : lists + pictures, one sheet
o=$1; f=$2; shift 2; n=0; L=""
for p in "$@"; do set -- $p; echo "##### $1 $2"; ./look.sh $1 $2 12 | grep -v '<' | head -20; ./img.sh $1 $2 $f $o/i$n.png CDS/P/DSS2/red CDS/P/PanSTARRS/DR1/color-i-r-g CDS/P/DESI-Legacy-Surveys/DR10/color; L="$L $o/i$n.png"; n=$((n+1)); done
env/bin/python -c "
import sys; from PIL import Image
a=[Image.open(p) for p in sys.argv[2:]]; w=Image.new('RGB',(a[0].width,405*len(a)),'red'); [w.paste(x,(0,405*i)) for i,x in enumerate(a)]; w.save(sys.argv[1])" $o/i.png $L
rm -f $o/i*.jpg
