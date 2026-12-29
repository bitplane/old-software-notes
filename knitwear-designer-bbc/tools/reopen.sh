. "$HOME/work/bbc/scripts/env.sh"; S=$W/scripts
k(){ bash $S/k.sh "$@"; }
brk(){ xdotool keydown Control_L; xdotool keydown 96; sleep 0.3; xdotool keyup 96; xdotool keyup Control_L; sleep 2; }
bash $S/stop.sh; bash $S/start.sh nova33k 5 k_all.ssd >/dev/null 2>&1
for f in R100 R101 RINCH SQ100 DR100 FREE; do
  brk; k t:"*DIR F" k:Return s:1 t:"PAGE=&1500" k:Return t:'CHAIN"PATMENU"' k:Return s:4 t:n s:3 k:Down s:.5 k:Down s:.5 k:Down s:.5 k:Down s:.5 k:Return s:3 t:$f k:Return s:6 p:r_$f
done
cd $W/shots; python3 -I $S/sheet.py reopen.png r_R100.png r_R101.png r_RINCH.png r_SQ100.png r_DR100.png r_FREE.png
