# in the box: make.sh NAME... : run each macro, wait for its last file, note what went wrong in make.log, shots/bad_NAME.png
export DISPLAY=:1361; W=~/work/allycad; C=$W/prefix/drive_c
for n in "$@"; do
  N=${n^^}; for q in txt/$n.txt mac/$N.MAC dos/$N.INI; do [ -f "$C/$q" ] && rm -- "$C/$q"; done
  [ -f $C/dos/$n.INI ] && rm -- "$C/dos/$n.INI"
  xdotool key Escape; sleep .2; xdotool mousemove 180 73 click 1; sleep .15; xdotool key ctrl+a; xdotool type --delay 12 "EXEC \"C:\\f\\$n.mac\""; sleep .1; xdotool key Return
  ok=; seen=
  for i in $(seq 40); do sleep .3
    [ $i -gt 12 ] && [ -z "$(xdotool getactivewindow getwindowname 2>/dev/null)" ] && { import -window root $W/shots/box_$n.png; seen="$seen [no title]"; xdotool key Return; sleep .5; }
    ls $C/dos | grep -qix "$n.ini" && { ok=1; break; }
    for id in $(xdotool search --onlyvisible --name . 2>/dev/null); do t=$(xdotool getwindowname $id 2>/dev/null); case "$t" in *AllyCAD*|"") ;; *) import -window root $W/shots/box_$n.png; seen="$seen [$t]"; xdotool key Return; sleep .3;; esac; done
  done
  [ -n "$ok$seen" ] && [ -n "$ok" ] || import -window root $W/shots/bad_$n.png
  echo "$n ${ok:-FAILED} $seen" | tee -a $W/scripts/make.log
done
