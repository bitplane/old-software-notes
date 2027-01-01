export DISPLAY=:119; W=$(dirname "$(dirname "$(readlink -f "$0")")"); source $W/scripts/lib.sh
# restart the program first, so that every picture comes from a fresh run
bash $W/scripts/run.sh 'wineserver -k; wineserver -w' ; bash $W/scripts/go.sh
while read s n; do
  opend $s
  wid=$(xdotool search --name '^FAST PLANS' | head -1); title=$(xdotool getwindowname $wid)
  case "$title" in *"[$s.PLN]"*|*"[$s.LYT]"*) shot r_$s; mv $W/shots/r_$s.png $W/reopened/$n.png; echo "ok $s $n";; *) echo "WRONG $s $n title=$title"; shot w_$s;; esac
done < $W/map.txt > $W/reopen.log 2>&1
echo DONE >> $W/reopen.log
