# usage: dialogs.sh PREFIX "TITLEX ITEMY NAME" ... : open each menu item, screenshot, press Return
W=${W:-$HOME/work/apple2}; D="python3 -I $W/scripts/drive.py"; p=$1; shift; L=()
for e in "$@"; do set -- $e; $D "p $1 51" "w 0.6" "r $1 $2" "w 4" "s $3" "k Return" "w 2.5"; L+=($W/shots/$3.png); done
montage -tile 3x -geometry 528x396+3+3 "${L[@]}" $W/shots/$p.png
