# in box: source; boot ROM MEM  -> fresh Hatari, program started, B1 active
W=$HOME/work/arcade-atari; export DISPLAY=:128; S=~/oldcad-data
boot() { # $1 rom file name, $2 MB
  [ -p $W/hatari.fifo ] && timeout 3 bash -c "echo 'hatari-shortcut quit' > $W/hatari.fifo"; sleep 2
  [ -f $W/hatari.pid ] && kill "$(cat $W/hatari.pid)" 2>/dev/null; sleep 1
  cd $W; if ! xdpyinfo >/dev/null 2>&1; then setsid Xvfb :128 -screen 0 640x400x24 -nolisten tcp -extension GLX >xvfb.log 2>&1 & echo $! > $W/xvfb.pid; sleep 1; fi
  rm -f hatari.fifo
  setsid $S/tools/sandbox --display 128 "$W" -- hatari --configfile "$W/hatari.cfg" --tos "$W/rom/$1" \
    --machine st --memsize $2 --monitor mono --sound off --confirm-quit off --fullscreen --zoom 1 \
    --statusbar off --drive-led off --mousewarp off --fastfdc on --printer "$W/printer.out" \
    --rs232-in /dev/null --rs232-out "$W/plotter.out" --cmd-fifo "$W/hatari.fifo" \
    --harddrive "$W/st" --auto 'C:\ARCADE\ARCADE.PRG' >$W/hatari.log 2>&1 &
  echo $! > $W/hatari.pid; sleep ${BOOTWAIT:-22}; }
# pointer: relative motion only; home goes to the bottom right corner
rel() { xdotool mousemove 320 200 mousemove_relative -- $1 $2; sleep 0.04; }
home() { for i in 1 2 3 4 5 6 7 8; do rel 100 60; done; X=639; Y=399; echo "$X $Y" > $W/m/pos; }
mv1() { read X Y < $W/m/pos; while [ $X != $1 ]; do d=$(( $1 - X )); [ $d -gt 40 ] && d=40; [ $d -lt -40 ] && d=-40; rel $d 0; X=$((X+d)); done
  while [ $Y != $2 ]; do d=$(( $2 - Y )); [ $d -gt 20 ] && d=20; [ $d -lt -20 ] && d=-20; rel 0 $d; Y=$((Y+d)); done; echo "$X $Y" > $W/m/pos; sleep 0.3; }
c() { mv1 $1 $2; sleep 0.3; xdotool mousedown ${3:-1}; sleep 0.15; xdotool mouseup ${3:-1}; sleep 0.8; }
k() { xdotool key --delay 150 "$@"; sleep 0.6; }
t() { xdotool type --delay 150 -- "$1"; sleep 0.5; }
s() { import -window root $W/shots/$1.png; }
start() { home; c 326 360; sleep 1; c 320 200; sleep 1; c 13 388; c 13 388; sleep 1; }
# menu TITLEX ENTRYY  (titles: Datei 107, Auswahl 171, Einst 267, Objekte 363, Zoom 423, Hilfe 475)
menu() { mv1 $1 250; mv1 $1 8; sleep 0.8; c $1 $2; sleep 1; }
box() { mv1 $1 $2; sleep 0.3; xdotool mousedown 1; sleep 0.4; mv1 $3 $4; sleep 0.3; xdotool mouseup 1; sleep 1; }
# menuq: open, jump to the entry in ONE motion and click at once
menuq() { mv1 $1 250; mv1 $1 8; sleep 1; rel 0 $(($2-8)); echo "$1 $2" > $W/m/pos; sleep 0.25; xdotool mousedown 1; sleep 0.15; xdotool mouseup 1; sleep 1.5; }
savel() { k j; sleep 1; c 13 388; sleep 2; k Escape; t $1; k Return; sleep 3; c 500 330; }
menud() { mv1 $1 250; mv1 $1 8; sleep 1; xdotool mousedown 1; sleep 0.3; rel 0 $(($2-8)); echo "$1 $2" > $W/m/pos; sleep 0.2; xdotool mouseup 1; sleep 1.5; }
