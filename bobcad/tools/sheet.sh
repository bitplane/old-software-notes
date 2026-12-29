# s.sh SHEET drive-args... : drive, then join shots (2 a row, 640x480 each) into shots/SHEET.png
. "$(dirname "$0")/env.sh"; S=$(dirname "$0"); sheet=$1; shift
names=(); prev=; for a in "$@"; do [ "$prev" = shot ] && names+=("$W/shots/$a.png"); prev=$a; done
bash $S/drive.sh "$@"
[ ${#names[@]} -gt 0 ] && montage -label '%t' -pointsize 18 "${names[@]}" -resize 640x480 -tile 2x -geometry 640x480+3+3 -background red $W/shots/$sheet.png
