# open each file in turn, screenshot the drawing area into sh/r-NAME.png, close
W=$(cd "$(dirname "$0")/.." && pwd); x=$W/s/x; export DISPLAY=:104
for f in "$@"; do $x "k Escape" "n OPEN" "n C:/T/$f" "w 2"; import -window root -crop 935x620+88+97 +repage $W/sh/r-$f.png; $x "k Escape" "n CLOSE" "w 1.5"; done
