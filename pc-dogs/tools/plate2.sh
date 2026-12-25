#!/bin/bash
# plate2.sh - on EMU_HOST: the practice piece again, with what the first try taught: sizes first, round the corners last
cd ~/tmp/pc-dogs-learn; tools/new PLATE w:1; export SLOW=1 DISPLAY=:611; date +%s > shots/t0
L(){ for a in "$@"; do W+=("l:$a"); done; }
W=(t:k); L LN1 X=60,Y=80 X=120,Y=0 X=0,Y=60 X=-120,Y=0 X=0,Y=-60 AC
L LT3 LN2 X=80,Y=110 X=80,Y=0 X=88,Y=102 X=0,Y=16 X=152,Y=102 X=0,Y=16 X=120,Y=90 X=0,Y=40 AC LT1
L DI2 X=60,Y=80 X=180,Y=80 X=120,Y=55 X=88,Y=118 X=152,Y=118 X=120,Y=160 X=180,Y=80 X=180,Y=140 X=205,Y=110 AC; W+=(s:pm1)
L LN5 X=88,Y=110 X=4,Y=0 A=360,L=4 X=152,Y=110 X=4,Y=0 A=360,L=4 X=120,Y=110 X=15,Y=0 A=360,L=15 AC
L DI5 X=131,Y=121 X=145,Y=150 AC LN22 10 LN17 X=60,Y=100 X=80,Y=80 X=160,Y=80 X=180,Y=100 X=180,Y=120 X=160,Y=140 X=80,Y=140 X=60,Y=120 AC
L TE2 TE17 X=60,Y=30 "COVER PLATE, 2 HOLES 8 MM" AC; W+=(s:pm2)
python3 tools/dogs.py "${W[@]}"; echo $(( $(date +%s) - $(cat shots/t0) )) seconds
unset SLOW; python3 tools/dogs.py l:FA40 w:3 s:pm3; tools/pc stop
