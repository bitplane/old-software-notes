# tools/box bash .../batch.sh LIST  : each line "name step step ..." runs on a fresh start of the program
J=try-cpc-amx-3d-zicon; W=$HOME/tmp/oc-$J; cd $W; mkdir -p shots
D=167; export DISPLAY=:167
while read -r name steps; do
  . $W/kit/cpc-drive.sh
  for k in x z Next Up Down Left Right; do xdotool keyup $k; done
  if [ -n "$(cpc_win)" ]; then cpc_focus; cpc_quit; sleep 3; fi
  . $W/start.sh >/dev/null 2>&1
  echo "== $name"; timeout 150 python3 $W/zz.py $steps shot:shots/$name.png </dev/null
  sleep 4; python3 -I kit/cpcdsk.py disks/data.dsk
done < $1
echo BATCHEND
