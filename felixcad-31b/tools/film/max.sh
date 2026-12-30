export DISPLAY=:314
for i in $(xdotool search --name FelixCAD); do n=$(xdotool getwindowname $i); case $n in FelixCAD*) w=$i;; esac; done
xdotool windowmove $w 0 0 windowsize $w 1280 718
