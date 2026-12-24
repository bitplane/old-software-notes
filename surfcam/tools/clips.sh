#!/bin/bash
# clips.sh NAME.EXT[:s][:t] ... - on the other computer: open each part, check the window title, fit it (isometric, :t = top), :s = shaded, crop the drawing area to shots/clips/NAME.png
cd ~/tmp/surfcam-learn; export PATH=$PWD/tools:$PATH DISPLAY=:351; mkdir -p shots/clips
for a in "$@"; do f=${a%%:*}; v=7; [[ $a == *:t* ]] && v=1
 m "get:c:\\work\\$f" w:.5; xdotool search --onlyvisible --name "SURFCAM" getwindowname | grep -qi "${f%.*}\.dem" || { echo "$f did not open"; m k:Escape k:Escape; continue; }
 m view:$v g:df w:.5 >/dev/null
 [[ $a == *:s* ]] && m g:dso w:.4 387,154 w:.4 423,173 w:.4 387,174 w:.4 423,193 w:.3 k:Return w:.4 k:Escape g:dsvd w:1.5 k:h w:2.5
 m m:1020,100 w:.2; import -display :351 -window root -crop 914x663+110+105 +repage -colors 32 PNG8:shots/clips/${f%.*}.png && echo "$f ok"; m k:Escape k:Escape
done
