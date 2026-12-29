#!/bin/sh
# sheet.sh OUT.png SCALE% NAME...: several screenshots on one sheet (2 columns), labelled by name.
W=${W:-$HOME/tmp/oc-try-technobox-cad4-win}; out=$1; sc=$2; shift 2
args=""; for n in "$@"; do args="$args -label $n $W/shots/$n.png"; done
montage $args -tile 2x -resize $sc% -geometry +3+3 -pointsize 14 $out
