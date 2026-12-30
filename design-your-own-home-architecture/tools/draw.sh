# sourced: save NAME = screenshot, Open-Apple-S, type name, Return, then Open-Apple-N
W=${W:-$HOME/work/apple2}; D="python3 -I $W/scripts/drive.py"
save() { $D "s d-$1" "k Alt_L+s" "w 3" "t $1" "k Return" "w 7" "s saved-$1" "k Alt_L+n" "w 3"; }
sheet() { local L=() n; for n in "$@"; do L+=($W/shots/saved-$n.png); done; montage -tile 3x -geometry 396x297+3+3 "${L[@]}" $W/shots/sheet.png; }
