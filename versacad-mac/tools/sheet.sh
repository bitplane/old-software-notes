#!/bin/bash
# sheet.sh OUT SHOT... : crop the 640x480 Mac screen out of each shot and put them on one sheet
cd ~/work/versacad-mac/shots; out=$1; shift; a=(); for s in "$@"; do convert $s.png -crop 640x480+191+133 +repage /tmp/c_$s.png; a+=(/tmp/c_$s.png); done
montage -tile 2x -geometry +4+4 -background red "${a[@]}" $out.png
