# typed.sh OUT cmd... : type each command on the command line, shot, sheet OUT.png
W=$HOME/work/terramodel; export DISPLAY=:145
out=$1; shift; tiles=()
for c in "$@"; do
  xdotool mousemove 290 925 click 1; sleep .3; xdotool type --delay 30 "$c"; xdotool key Return; sleep 2.2
  f=$W/shots/it/c_$c.png; import -window root $f
  convert \( $f -resize 400x300 \) \( $f -crop 600x115+0+845 +repage -background white -gravity north -extent 600x300 \) +append -gravity southeast -fill blue -pointsize 28 -annotate +5+5 "$c" $W/shots/it/c_$c.t.png
  tiles+=($W/shots/it/c_$c.t.png)
  xdotool key Escape; sleep .4; xdotool mousemove 640 512 click 1; sleep .6; xdotool key Escape; sleep .4; xdotool key Escape; sleep .4; xdotool mousemove 319 925 click 1; sleep .4; xdotool key Escape; sleep .4
done
montage "${tiles[@]}" -tile 2x -geometry +4+4 -resize 70% $W/shots/$out.png
