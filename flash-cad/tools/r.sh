# r.sh SHEET ACTIONS... : drv.sh actions, then a sheet of the shots taken in this call
W=$HOME/work/flash-cad; S=$1; shift
names=(); for a in "$@"; do [ "${a%%:*}" = shot ] && names+=($W/shots/${a#shot:}.png); done
bash $W/s/drv.sh "$@" >/dev/null 2>&1
[ ${#names[@]} -gt 0 ] && DISPLAY=:260 montage -label %t -pointsize 14 -fill black "${names[@]/%/[640x350+192+184]}" -tile 2x -geometry 640x350+3+3 $W/$S.png
