# sweep.sh LIST OUT : try menu items from LIST (label|menux|y[|subx|suby]), one shot each, sheet OUT.png
W=$HOME/work/terramodel; export DISPLAY=:145
mv_(){ xdotool mousemove $1 $2; sleep ${3:-.4}; }
tiles=()
while IFS='|' read -r lab mx y sx sy; do
  mv_ $mx 37; xdotool click 1; sleep .6
  if [ -n "$sx" ]; then mv_ $((mx+40)) $y .8; mv_ $sx $y .4; mv_ $sx $sy .3; else mv_ $((mx+30)) $y .3; fi
  xdotool click 1; sleep ${WT:-2.5}
  f=$W/shots/it/$lab.png; import -window root $f
  convert \( $f -resize 400x300 \) \( $f -crop 600x115+0+845 +repage -background white -gravity north -extent 600x300 \) +append -gravity southeast -fill blue -pointsize 28 -annotate +5+5 "$lab" $W/shots/it/$lab.t.png
  tiles+=($W/shots/it/$lab.t.png)
  mv_ 640 512 .2; xdotool click 1; sleep .8; xdotool key Escape; sleep .5; xdotool key Escape; sleep .5; mv_ 319 925 .2; xdotool click 1; sleep .4; xdotool key Escape; sleep .5
done < $1
montage "${tiles[@]}" -tile 2x -geometry +4+4 -resize 80% $W/shots/$2.png
