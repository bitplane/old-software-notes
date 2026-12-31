# pass2.sh : after a restart, open every FLX 3.0 drawing, picture, WMF, and for the picks R13 and R14 DWG through the Save As dialog
W=$(cd "$(dirname "$0")/.." && pwd); export N=131 DISPLAY=:131; x=$W/s/x; T=$W/wp/drive_c/T; mkdir -p $W/pic
picks=" empty line line-end54 line-3d line-layer-blue line-layer-frozen line-layer-locked line-layer-off line-color-red line-thick linetype circle-r2 circle-ucs arc arc-across0 point rectangle ellipse polyline polyline-closed polyline-arc poly-taper polyline-bspline polyline-curve ring face2d face3d poly3d polyface mesh3x2 text-h05 text-center text-accent text-style-set hatch-a0 hatch-hole dim-hor dim-ver dim-rad dim-angle3p dim-style part-insert part-insert-xy part-insert-r45 part-nested att-insert view-named ucs-named xdata viewport group xref light-point many-400-lines all "
sv() { $x "n SAVEAS" "w 1.2" "c 450 422" "k End shift+Home" "t C:\\T\\$1" "c 610 452" "w 0.3" "k $2" "w 0.2" "k Return" "w 0.3" "c 673 424" "w 1.5"; }
$x "k Escape" "k Escape" 'n (setvar "FILEDIA" 1)' 'n (setvar "EXPERT" 1)'
for l in ${LIST:-$T/*.LST}; do n=$(basename $l .LST); [ $n = part-source ] && continue; U=${n^^}
  [ -f $W/pic/$n.png ] && [ -z "${LIST-}" ] && continue
  $x "k Escape" "n QOPEN" "n C:/T/$U.FLX" "w 0.8" "m 40 640" "w 0.4"
  import -window root -crop 1022x738+0+0 +repage $W/pic/$n.png
  $x "n QWMFOUT" "n E" "n F" "n C:/T/$n.wmf" "w 0.4"
  case $picks in *" $n "*) sv $n-r13.dwg "Down Down Down"; sv $n-r14.dwg "Down Down Down Down";; esac
  $x "k Escape" "n CLOSE" "w 0.7"; echo $n
done; echo finished
