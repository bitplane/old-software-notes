#!/bin/bash
# source me (DISP=2730 by default). Points are guest screen points (800x600).
#   grabmouse, moveto X Y, clk X Y, rclkat X Y, dbl X Y, drag X1 Y1 X2 Y2, key NAMES.., typ TEXT, shot FILE, sheet OUT FILES..
export DISPLAY=:${DISP:-2730}
grabmouse() { xdotool mousemove 720 630; sleep .3; btn; sleep .5; }   # once after each start
moveto() { local i; for i in $(seq 50); do xdotool mousemove_relative -- -20 -20; sleep .01; done; sleep .2; local x=$1 y=$2
  while [ $x -gt 0 ] || [ $y -gt 0 ]; do local a=$((x>20?20:x)) b=$((y>20?20:y)); xdotool mousemove_relative -- $a $b; x=$((x-a)); y=$((y-b)); sleep .01; done; sleep .2; }
btn() { xdotool mousedown 1; sleep .08; xdotool mouseup 1; }
rclk() { xdotool mousedown 3; sleep .08; xdotool mouseup 3; sleep .5; }
clk() { moveto $1 $2; btn; sleep .5; }
rclkat() { moveto $1 $2; rclk; }
dbl() { moveto $1 $2; btn; sleep .1; btn; sleep .5; }
key() { local k; for k in "$@"; do
  case $k in *+*) xdotool keydown ${k%+*}; sleep .08; xdotool keydown ${k#*+}; sleep .08; xdotool keyup ${k#*+}; xdotool keyup ${k%+*};;
             *) xdotool keydown $k; sleep .08; xdotool keyup $k;; esac; sleep .25; done; }
typ() { xdotool type --delay 90 "$1"; sleep .4; }
rel() { local x=$1 y=$2; while [ $x -ne 0 ] || [ $y -ne 0 ]; do local a=$x b=$y; [ $a -gt 20 ] && a=20; [ $a -lt -20 ] && a=-20; [ $b -gt 20 ] && b=20; [ $b -lt -20 ] && b=-20; xdotool mousemove_relative -- $a $b; x=$((x-a)); y=$((y-b)); sleep .01; done; sleep .3; }
drag() { moveto $1 $2; xdotool mousedown 1; sleep .3; rel $(($3-$1)) $(($4-$2)); xdotool mouseup 1; sleep .5; }
shot() { import -window root -crop 800x600+320+312 +repage "$1"; }
# sheet OUT.png a.png b.png ...   two across, half size, each labelled with its file name
sheet() { local out=$1; shift; montage -label '%t' "$@" -tile 2x -geometry 400x300+3+3 -pointsize 14 "$out"; }
# 2.0 helpers
saveas() { key alt+f a; sleep 1.5; typ "$1"; sleep .8; key Return; sleep 2.5; }        # File > Save as
new() { key alt+f n; sleep 2; }                                               # File > New
tool() { clk 14 $1; }   # y: select 111 wall 138 wire 165 area 191 line 218 rect 244 polygon 272 arc 299 text 326 circle 353 ellipse 380 fill 407 freehand 434
ribbon() { clk $1 55; } # x: floor 27 stair 58 spiral 89 rail 121 door 159 window 190 load 221 adjust 260 in 299 out 330 zwin 364 ext 395 dimen 431 area 462 paste 501 undo 539 redo 571
