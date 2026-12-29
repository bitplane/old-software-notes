# source inside the box, after start2.sh: text and disks through the monitor, joystick through xdotool
. $HOME/work/cad-gem-c64/scripts/e.sh
mon() { timeout 10 bash -c 'printf "%s\n" "$1" > "$2"' _ "$1" $W/kb.fifo; sleep 1; }
# text into the C64 keyboard buffer; \x0d is RETURN. Lower case gives unshifted letters.
kb() { mon "keybuf $1"; sleep ${2:-2}; }
attach() { mon "attach \"$1\" 8"; sleep 2; }
warp() { mon "warp $1"; }
fresh() { [ -f $W/vice.pid ] && kill $(cat $W/vice.pid) 2>/dev/null; sleep 3; attach_=; bash $W/scripts/start2.sh >/dev/null 2>&1; sleep 4; focus; warp on; sleep 25; warp off; sleep 4; settle; }
newfig() { main create; settle; kb "$1\x0d" 3; settle; kb 'y\x0d' 4; settle; sleep 4; }
v() { kb "$1\x0d" 1.5; settle; }
pt() { v $1; v $2; kb "$3" 1.5; P=$((P+1)); top $(printf %02d $P); v ''; }
# the arrow is sprite 0: read it back and steer to sprite coordinates (screen pixel + 24, + 50)
pos() { local r hi n; for n in 1 2 3; do : > $W/relay.log; mon 'm d000 d010'
    for t in 1 2 3 4 5 6; do grep -aq '>C:d010 ' $W/relay.log && break; sleep .5; done
    r=($(grep -ao '>C:d000 .*' $W/relay.log | head -1 | awk '{print $2,$3}')); hi=$(grep -ao '>C:d010  [0-9a-f]*' $W/relay.log | head -1 | awk '{print $2}')
    [ -n "${r[1]:-}" ] && break; done
  [ -n "${r[1]:-}" ] || { echo "no sprite position"; exit 1; }; PX=$((16#${r[0]} + 256*(16#${hi:-0} & 1))); PY=$((16#${r[1]})); }
goto() { local n d ad key t lx=-1 ly=-1 bx=1 by=1
  for n in $(seq 1 25); do pos
    if [ $((PX-$1)) -gt 5 ] || [ $((PX-$1)) -lt -5 ]; then d=$(($1-PX)); [ $PX = $lx ] && bx=$((bx+1)); lx=$PX; [ $d -gt 0 ] && key=right || key=left; t=$bx
    elif [ $((PY-$2)) -gt 4 ] || [ $((PY-$2)) -lt -4 ]; then d=$(($2-PY)); [ $PY = $ly ] && by=$((by+1)); ly=$PY; [ $d -gt 0 ] && key=down || key=up; t=$by
    else return 0; fi
    ad=${d#-}; j $key $(awk -v a=$ad -v b=$t 'BEGIN{h=a*0.004+0.04*b; if(h>1.2)h=1.2; print h}')
  done; echo "goto $1 $2 stopped at $PX $PY"; }
click() { goto $1 $2; fire; sleep ${3:-5}; settle; }
# a word on the top row: it only answers with the arrow pushed right up (sprite y 50)
menu() { goto $1 58; j up 1; fire; sleep ${2:-5}; settle; }
join_() { local x; for x in "$@"; do case $x in r) kb '\x0d' 1;; p) kb '+' 1;; esac; settle; done; }
stop_() { k Escape; sleep 4; settle; }
MCREATE=48 MEDIT=108 MVIEW=172 MDISK=240; DLOAD=55 DSAVE=113 DFILES=308
# DISK > SAVE with our disk in the drive for the name; $1 name, $2 = y/n answer to "save as one figure?"
save2() { menu $MDISK; menu $DSAVE 7; [ -n "${2:-}" ] && { shot ask_$1; kb "$2\x0d" 4; settle; }; shot name_$1; attach $W/draw2.d64; kb "$1\x0d" 6; settle; settle; shot saved_$1; attach $W/cadgem.d64; }
# DISK > LOAD the first file of disk $1, then VIEW; picture $2
reload() { fresh; menu $MDISK; menu $DLOAD 6; attach $W/$1; fire; sleep 8; settle; shot list_$2; click 40 62 8; attach $W/cadgem.d64; menu $MVIEW 8; shot $2; }
