export DISPLAY=:350
for w in $(xdotool search --onlyvisible --name ""); do g=$(xdotool getwindowgeometry $w | awk '/Geometry/{print $2}'); case $g in
 65x265) xdotool windowmove $w 4 90;; 65x133) xdotool windowmove $w 4 358;; 65x111) xdotool windowmove $w 938 440;; 74x150) xdotool windowmove $w 930 120;; esac; done
