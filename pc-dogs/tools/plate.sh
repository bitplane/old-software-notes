#!/bin/bash
# plate.sh - on EMU_HOST: the practice piece, a cover plate, typed and pointed at the speed of a hand
cd ~/tmp/pc-dogs-learn; tools/new PLATE1 w:1; export SLOW=1 DISPLAY=:611; date +%s > shots/t0
L(){ for a in "$@"; do W+=("l:$a"); done; }
W=(t:k); L LN1 X=60,Y=80 X=120,Y=0 X=0,Y=60 X=-120,Y=0 X=0,Y=-60 AC; W+=(s:pl1)
L LN22 N=10 LN17 X=60,Y=100 X=80,Y=80 X=160,Y=80 X=180,Y=100 X=180,Y=120 X=160,Y=140 X=80,Y=140 X=60,Y=120 AC; W+=(s:pl2)
L LN5 X=88,Y=110 X=4,Y=0 A=360,L=4 X=152,Y=110 X=4,Y=0 A=360,L=4 X=120,Y=110 X=15,Y=0 A=360,L=15 AC; W+=(s:pl3)
L LT3 LN2 X=80,Y=110 X=80,Y=0 X=88,Y=102 X=0,Y=16 X=152,Y=102 X=0,Y=16 X=120,Y=90 X=0,Y=40 AC LT1; W+=(s:pl4)
L DI2 X=60,Y=80 X=180,Y=80 X=120,Y=55 X=88,Y=110 X=152,Y=110 X=120,Y=160 X=180,Y=80 X=180,Y=140 X=205,Y=110 AC DI5 X=131,Y=121 X=150,Y=175 AC; W+=(s:pl5)
L TE2 TE17 X=60,Y=30 "T=/COVER PLATE  2 HOLES D8/" AC; W+=(s:pl6)
python3 tools/dogs.py "${W[@]}"; echo $(( $(date +%s) - $(cat shots/t0) )) seconds
