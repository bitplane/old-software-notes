# usage: menus.sh PREFIX "X ..."  : hold each menu title, screenshot, release on the title
W=${W:-$HOME/work/apple2}; D="python3 -I $W/scripts/drive.py"; i=0; L=()
for x in $2; do i=$((i+1)); $D "p $x 51" "w 0.8" "s $1$i" "r $x 51"; L+=($W/shots/$1$i.png); done
montage -tile 3x -geometry 528x396+3+3 "${L[@]}" $W/shots/$1.png
