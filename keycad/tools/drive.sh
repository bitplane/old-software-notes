# source me:  N=2713; . drive.sh
export DISPLAY=":${N:?set N}"
W=${W:-$HOME/tmp/oc-try-keycad}
win() { xdotool search --class dosbox | tail -1; }
key() { for k in "$@"; do xdotool keydown "$k"; sleep .08; xdotool keyup "$k"; sleep .15; done; }
type_() { xdotool type --delay 120 -- "$1"; sleep .2; }
mv_() { xdotool mousemove "$1" "$2"; sleep .3; }
click() { mv_ "$1" "$2"; xdotool mousedown ${3:-1}; sleep .15; xdotool mouseup ${3:-1}; sleep .5; }
shot() { import -window root "$W/shots/$1.png"; }
# crop to the 640x480 program screen -> shots/NAME.png
crop() { shot full; convert $W/shots/full.png -crop 640x480+192+184 +repage $W/shots/$1.png; }
# program pixel (0..639, 0..479) -> click; kc_click X Y [button]
pc() { mv_ 200 200; click $((192+$1)) $((184+$2)) ${3:-1}; }
pm() { mv_ $((192+$1)) $((184+$2)); }
# --- KeyCAD helpers (from the empty main screen) ---
pt() { type_ "$1"; key Return; sleep .3; }          # typed absolute point "x,y" (in real units)
esc() { key Escape Escape Escape Escape; sleep .3; }
# kc_file s NAME  = File > Save ; kc_file l NAME = File > Load
kc_file() { key f $1; sleep 1.5; key f; type_ "$2"; key Return; sleep .4; pc 297 232; sleep 1.5; }
kc_new() { key f n; sleep 1; key Return; sleep 1.2; }  # if it asks to confirm, see notes
# Window-select everything (needs WINDOW mode: panel button W at 552,128) and end the selection
selall() { pt 0.1,0.1; pt 10,8; sleep .8; key Escape; sleep .8; }
# blank sheet with an L: line (1,1)-(6,1) and line (1,1)-(1,5)
corner() { esc; kc_new; key d l; pt 1,1; pt 6,1; esc; key d l; pt 1,1; pt 1,5; esc; }
# kc_exp ROW NAME : File > Transfer > Export; ROW = list line y: KCF 93, LIB 106, DXF 120, PLT 133, PCX 147,
# BIN 160, PIC 174 (WPG: scroll with the down arrow at 214,180 first). kc_imp is the same list for Import.
kc_exp() { key f t; key e; sleep 1; pc 285 $1; sleep 1.5; key f; type_ "$2"; key Return; sleep .4; pc 297 232; sleep 2; }
kc_imp() { key f t; key i; sleep 1; pc 285 $1; sleep 1.5; key f; type_ "$2"; key Return; sleep .4; pc 297 232; sleep 2; }
