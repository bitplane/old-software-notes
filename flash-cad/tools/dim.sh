. $HOME/work/flash-cad/s/lib.sh
n=0; for name in ROOM0004 ROOM0005; do n=$((n+1)); bash $W/s/base.sh
d k:1 M:481,192 e M:112,347 e k:9 k:Home k:"$(r 26 Left)" k:"$(r 16 Down)" e s:1 f:20,0 s:1 k:Home k:"$(r 22 Down)" s:1 e s:2 shot:b$n k:9
save $name; done
