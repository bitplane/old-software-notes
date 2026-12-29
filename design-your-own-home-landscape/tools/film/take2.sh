W=~/work/dyoh-land
for f in "$@"; do bash $W/scripts/q.sh $W/film/$f.steps 600; done
bash $W/scripts/dn.sh
