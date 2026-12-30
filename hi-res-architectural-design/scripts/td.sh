W=$HOME/work/hires-arch
for p in "$@"; do python3 -I $W/scripts/td.py $p && bash $W/scripts/run.sh $W/run/td$p.txt || exit 1; done
