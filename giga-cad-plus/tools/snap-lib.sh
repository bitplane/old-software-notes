cd ~/work/giga-cad-plus
V=home/.config/vice
g(){ python3 -I ex4/g.py "$@"; }
sheet(){ python3 -I ex4/sheet.py ex4/sheet.png "$@"; }
keep(){ g k:Alt_L+F11 w:3; cp $V/C64SC.vsf ex4/$1.vsf; }
back(){ cp ex4/$1.vsf $V/C64SC.vsf; g k:Alt_L+F10 w:3; }
bw(){ g won w:${1:-8} woff w:1; }
key(){ g h:$1:0.6 w:${2:-3}; }
menu(){ g go:$1,118 j:up:0.5 f w:2; }
free(){ DISPLAY=:132 xdotool keyup Alt_L F10 F11 KP_Add KP_Subtract KP_Divide KP_Multiply KP_Enter; sleep 1; }
back(){ cp ex4/$1.vsf $V/C64SC.vsf; g k:Alt_L+F10 w:3; free; }
shut(){ for i in 1 2 3; do e=$(DISPLAY=:132 xdotool search --onlyvisible --name 'VICE Error' | head -1); [ -z "$e" ] && break; DISPLAY=:132 xdotool windowactivate --sync $e key Escape; sleep 1; e=$(DISPLAY=:132 xdotool search --onlyvisible --name 'VICE Error' | head -1); [ -n "$e" ] && { DISPLAY=:132 xdotool mousemove --window $e 200 105 click 1; sleep 1; }; done; }
back(){ cp ex4/$1.vsf $V/C64SC.vsf; g woff k:Alt_L+F10 w:3; shut; free; g woff; echo 120 > speed; }
restart(){ g k:Alt_L+q; sleep 4; kill "$(cat vice.pid)" 2>/dev/null; sleep 1; bash ex4/start2.sh 132; sleep 7; }

grab(){ keep $1; python3 -I ex4/vsf2d64.py ex4/$1.vsf ex4/$1.d64; c1541 ex4/$1.d64 -read "$2" "ex4/files/$2" >/dev/null 2>&1; ls -l ex4/files; }
