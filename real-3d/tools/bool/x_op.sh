# x_op.sh TAG Y FIRST SECOND GONE (list rows: cube 495, sphere 471): operation, Info, turn both, render, delete GONE, render
J=$(cd "$(dirname "$0")" && pwd); . $J/lib2.sh
T=$1; Y=$2; A=$3; B=$4; G=$5
ren() { d q sleep:9 290,228,1 sleep:2 804,519,1; sleep ${R:-35}; shot $1; exitr; d 644,519,1 sleep:8; }
# yaw 30 deg in the top view, then pitch 30 deg in the side view, about the box centre
turn() { d 564,$1,1 sleep:2 a sleep:3 230,620,1 sleep:2 330,620,1 sleep:2 317,670,1 sleep:5; d a sleep:3 785,215,1 sleep:2 785,115,1 sleep:2 835,128,1 sleep:5; }
d 564,$A,1 sleep:2; m 344 57 347 141 430 141 430 $Y; sleep 3; d 564,$B,1 sleep:2 570,699,1 sleep:6
s ${T}_a
for r in 471 495; do d 564,$r,1 sleep:2 i sleep:4; shot ${T}_i$r; d 426,236,1 sleep:2 850,236,1 sleep:4; done
turn 471; turn 495; s ${T}_t
ren ${T}_r1
d 564,$G,1 sleep:2 d sleep:3 160,400,1 sleep:5; s ${T}_g
ren ${T}_r2
