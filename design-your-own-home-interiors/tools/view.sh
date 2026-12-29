# view.sh OUT NAME... : contact sheet of pictures, 640x400 each (outside the box)
cd /home/brett/tmp/oldcad-box/oc-try-dyoh-int; o=$1; shift; a=(); for n in "$@"; do a+=(\( shots/$n.png -crop 640x200+32+16 +repage -filter point -resize '640x400!' -set label $n \)); done
montage "${a[@]}" -tile ${T:-2}x -geometry +4+4 tmp/$o.png
