cd $HOME/work/minicad
bash steps/start.sh >/dev/null 2>&1
. ./lib.sh
# close Resources, Attributes, Obj Info; move palettes off the drawing
c 258 37; c 152 88; c 290 87; sleep 2
for w in $(xdotool search --onlyvisible --name ""); do g=$(xdotool getwindowgeometry $w | awk '/Geometry/{print $2}'); case $g in
 65x265) xdotool windowmove $w 788 49;; 65x111) xdotool windowmove $w 785 388;; 65x133) xdotool windowmove $w 900 292;; esac; sleep 0.3; done
sleep 2; import -window root shots/restart.png
