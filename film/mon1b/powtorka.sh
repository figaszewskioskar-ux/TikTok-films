#!/bin/bash
# po pierwszym przebiegu dokańcza ujęcia, które padły z braku pamięci (gotowe klatki są pomijane)
cd "$(dirname "$0")"; while [ ! -f render.log ]; do sleep 20; done; mv render.log render1.log
for k in 1 2 3 4; do mv log$k.log log${k}_1.log; done; ./render.sh; mv render.log render2.log
