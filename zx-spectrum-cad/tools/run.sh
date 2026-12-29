# run.sh NAME CMD... : run d.sh commands (inside the box), then montage all shots taken into shots/NAME-m.png
W=$HOME/work/zx-spectrum-cad; N=$1; shift
bash $W/scripts/d.sh "$@"
F=(); for a in "$@"; do case $a in p:*) F+=("$W/shots/${a#p:}.png");; esac; done
[ ${#F[@]} -gt 0 ] && montage -label %t "${F[@]}" -geometry +4+4 -tile 3x $W/shots/$N-m.png
