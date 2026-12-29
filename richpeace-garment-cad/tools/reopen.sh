# in the box: open each C:\t\NAME.dgs, screenshot, and for the pieces export ASTM DXF
cd $HOME/work/richpeace-garment-cad/scripts; export DISPLAY=:112
for n in "$@"; do
  xdotool key ctrl+o; sleep 1.5; bash x.sh click 620 546; xdotool key End shift+Home; xdotool type --delay 40 "C:\\t\\$n.dgs"; xdotool key Return; sleep 2.5
  xdotool mousemove 800 800; xdotool mousedown 1; sleep 0.1; xdotool mouseup 1; sleep 0.3; xdotool key Escape; sleep 1
  import -window root ../shots/re-$n.png
  case $n in 02-*|03-*|04-*|05-*|06-*)
    bash x.sh click 14 37 click 60 305 wait 1 key Return wait 1.5 key Return wait 1.5 ;;
  esac
done
