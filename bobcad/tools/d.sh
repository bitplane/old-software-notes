# tools/box timeout 200 bash d.sh SHEET ARGS...   runs drive.sh ARGS, then joins the shots taken (2 a row) into shots/SHEET.png
. "$(dirname "$0")/env.sh"; S=$(dirname "$0"); sheet=$1; shift
names=(); prev=; for a in "$@"; do [ "$prev" = shot ] && names+=("$W/shots/$a.png"); prev=$a; done
bash $S/drive.sh "$@"
[ ${#names[@]} -gt 0 ] && montage "${names[@]}" -tile 2x -geometry 800x600+4+4 -background red $W/shots/$sheet.png
