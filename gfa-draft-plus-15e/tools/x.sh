export W=$HOME/work/gfa-draft-plus-15e
. $W/scripts/d.sh
# menu MENU_X ITEM_Y : open a menu by hovering, click an item
menu() { m 300 200 0.2; m $1 10 0.6; c $1 $2 1 1; }
t() { DISPLAY=:123 xdotool type --delay 90 -- "$1"; sleep 0.3; }
# cmd "text" : type one command in command mode (pointer must be on the drawing)
cmd() { t "${1:0:1}"; sleep 1.2; t "${1:1}"; k Return; sleep 1.5; }   # the first key opens the box; keys sent at once are lost
sheet() { (cd $W; montage -label %t -geometry 640x400+4+4 -tile 2x "$@" sheet.png); }
# File menu x=487: Save image as y=44, Read image y=60. Image menu x=427: Delete image y=100.
# Drawing area: screen x = 5 + 4*mm, screen y = 380 - 4*mm (start view, scale 1:1).
edit() { c 300 200 3 1; c 300 200 3 1; }   # right click twice leaves a mode
com() { menu 355 252; c 300 200 1 1; }         # Options > Commands
newimg() { menu 427 100; c 267 232 1 1.5; }
saveas() { menu 487 44; name "$1"; }
pt() { echo $((5+4*$1)) $((380-4*$2)); }
at() { m $1 $2 0.4; }
drag() { m $1 $2; DISPLAY=:123 xdotool mousedown 1; sleep 0.4; m $3 $4 0.6; DISPLAY=:123 xdotool mouseup 1; sleep 0.6; }
opt() { menu 355 $1; }
rect() { com; cmd "MA 20,20;DA 80,20;DA 80,50;DA 20,50;DA 20,20"; edit; }
sym() { menu 283 $1; }
win() { menu 215 $1; }
box() { drag 65 340 345 160; }    # selection window round RECT (screen pixels)
name() { sleep 3; k Escape; sleep 0.5; k Escape; sleep 0.5; t "$1"; k Return; sleep 4; }   # fill in an open file selector; the first Escape is often lost
selopen() { s _sel 0.2; [ "$(compare -metric AE $W/_sel.png[105x16+265+47] $W/selector.png null: 2>&1 | cut -d' ' -f1)" = 0 ]; }
rd() { menu 487 60; name "$1"; selopen && { k Return; sleep 4; }; selopen && { name "$1"; }; }
