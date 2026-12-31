#!/bin/bash
# sheet.sh OUT name1 name2 ... : montage of shots (2 across, half size)
W=${OC_WORK:-~/work/3d-home-architect-11}
o=$1; shift; f=(); for n in "$@"; do f+=("$W/shots/$n.png"); done
montage -label '%t' "${f[@]}" -tile ${TILE:-2x} -geometry ${GEO:-400x300+3+3} "$W/shots/$o.png"
