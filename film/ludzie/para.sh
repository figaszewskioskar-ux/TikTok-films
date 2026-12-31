#!/bin/bash
# para.sh "Halina|{}" "Zdzisiek|{}" … → pa.png
S=/tmp/claude-0/s/730368322119/scratchpad; i=0; L=""
for a in "$@"; do i=$((i+1)); L="$L $S/p$i.png"; rm -f $S/p$i.png; timeout 110 /opt/bl/v/bin/python ${T:-t3.py} "${a%%|*}" p$i.png "${a#*|}" 2>&1 | grep -E "Error|line [0-9]+, in (__init|mod|[a-z_]+)" | tail -4 & done; wait
python3 - $L <<'Q'
import sys; from PIL import Image
a=[Image.open(x).convert('RGB') for x in sys.argv[1:]]; w,h=a[0].size; n=min(len(a),4); r=-(-len(a)//n); o=Image.new('RGB',(w*n,h*r)); [o.paste(q,(i%n*w,i//n*h)) for i,q in enumerate(a)]; o.save('/tmp/claude-0/s/730368322119/scratchpad/pa.png')
Q
