# reopen.sh : every drawing in names.txt: load it, save it again under Re/, picture of the drawing screen
J=~/work/ultradesign; export DISPLAY=:479; L=$J/reopen.log
d() { python3 -B -I $J/amiga/drive.py 479 "$@"; }
lm() { xdotool keydown Super_L; sleep .25; xdotool keydown m; sleep .12; xdotool keyup m; sleep .15; xdotool keyup Super_L; sleep .8; }
while read i n; do
  d "@take r$i.uucm" Return
  for k in $(seq 60); do [ -f "$J/UD_Disk1/z-$n.uvw.info" ] && break; sleep .5; done
  sleep 1.5; lm; d 500,48 sleep:1.2; import -window root $J/out/shot-$n.png; lm; d 300,300,1
  echo "$i $n $([ -f "$J/UD_Disk1/z-$n.uvw" ] && echo ok || echo MISSING)" >>$L
done <$J/${NAMES:-names.txt}
echo END >>$L
