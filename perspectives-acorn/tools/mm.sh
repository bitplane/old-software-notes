#!/bin/bash
# mm.sh OUT TILE SCALE FILES... : contact sheet in shots/
o=$1; t=$2; s=$3; shift 3; cd $HOME/tmp/oc-learn-perspectives-acorn/shots; montage -label %t -pointsize 14 "$@" -tile $t -geometry $s+3+3 $o
