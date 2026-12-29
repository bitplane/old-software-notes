# run in the box, app running with the drawing window maximized: reopen.sh FILE...
# opens each file in C:\drawings with the Open icon (Ctrl+O is ignored while the command line has focus), Zoom All, crops the canvas to shots/re_FILE.png
W=$HOME/work/allycad; D="bash $W/scripts/d.sh"
for f in "$@"; do
  $D - "c 72 102" "s 1" "t C:\\drawings\\$f" "k Return" "s 2" "c 180 73" 'l #zoom "A"' "s 1"
  DISPLAY=:111 import -window root -crop 856x580+104+140 $W/shots/re_$f.png
done
