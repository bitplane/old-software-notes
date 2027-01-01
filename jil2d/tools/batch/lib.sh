# source inside the box. JIL2D 1b on Hatari + EmuTOS, hidden display 471
W=~/work/jil2d
SHOP=${SHOP:?set SHOP to the workshop root}
export DISPLAY=:471
start() {   # start [drive]
  D=${1:-drive}
  Xvfb :471 -screen 0 640x400x24 -nolisten tcp >$W/out/xvfb.log 2>&1 & XP=$!
  sleep 1
  rm -f $W/out/fifo
  SDL_VIDEODRIVER=x11 SDL_AUDIODRIVER=dummy SDL_VIDEO_X11_XSHM=0 nice -n 10 $SHOP/tools/sandbox --display 471 $W -- hatari --confirm-quit off \
    --tos $SHOP/shared/emutos/original/emutos/x/emutos-1024k-1.3/etos1024k.img --machine ste --memsize 4 --cpuclock 16 --monitor mono \
    --sound off --mousewarp off --statusbar off --drive-led off --window --zoom 1 --borders off --fast-forward on --fastfdc on \
    --cmd-fifo $W/out/fifo --harddrive $W/$D --auto 'C:\JIL2D.PRG' >$W/out/hatari.log 2>&1 & HP=$!
}
warp() { [ -p $W/out/fifo ] && timeout 3 bash -c "echo 'hatari-option --fast-forward $1' > $W/out/fifo"; }
shot() { import -window root $W/shots/$1.png; }
click() { xdotool mousemove $1 $2; sleep .4; xdotool mousedown 1; sleep .15; xdotool mouseup 1; }
typ() { local c=$1; xdotool key Insert; sleep .3
  while [[ $c == *-* ]]; do p=${c%%-*}; [ -n "$p" ] && xdotool type --delay 90 "$p"; xdotool key KP_Subtract; sleep .1; c=${c#*-}; done
  [ -n "$c" ] && xdotool type --delay 90 "$c"; xdotool key Return; }
stop() { kill $HP 2>/dev/null; sleep 1; kill $XP 2>/dev/null; wait 2>/dev/null; }
