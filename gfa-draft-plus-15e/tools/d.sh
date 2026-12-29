# Helpers: ". $W/scripts/d.sh" in a script run by tools/box. Coordinates are screen pixels (640x400).
#   m X Y [wait]           move (hover over a menu title to open it)
#   c X Y [button] [wait]  move and click; button 2 is the right mouse button for drive.py
#   b [button] [wait]      click where the pointer is
#   k KEY...               xdotool keys          s NAME [wait]   screenshot to WORK/NAME.png
W=${W:-$HOME/work/gfa-draft-plus-15e}
D="python3 $W/scripts/drive.py $W :123 --desktop"
m() { $D move $1 $2; sleep ${3:-0.3}; }
c() { $D move $1 $2; sleep 0.3; $D button ${3:-1}; sleep ${4:-0.8}; }
b() { $D button ${1:-1}; sleep ${2:-0.8}; }
k() { for x in "$@"; do DISPLAY=:123 xdotool key --delay 60 $x; sleep 0.1; done; sleep 0.4; }
s() { sleep ${2:-0.5}; import -display :123 -window root $W/${1:-s}.png; }
