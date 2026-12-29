J=${J:?set J to your work folder}
save() { echo "amiga:a sleep:3 amiga:s sleep:5 500,385,1 amiga:x @$1 Return sleep:2 367,406,1 sleep:6"; }
load() { echo "amiga:l sleep:5 535,274,1 amiga:x @Results: Return sleep:3 500,385,1 amiga:x @$1 Return sleep:2 367,406,1 sleep:6"; }
del="amiga:a sleep:3 amiga:d sleep:5"
prim="297,103 down:3 310,209 460,209 460,241 up:3 sleep:7"
d() { tools/box timeout ${T:-150} python3 $J/amiga/drive.py ${N:?display} "$@"; }
