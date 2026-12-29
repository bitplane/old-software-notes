#!/bin/bash
# pages.sh N PREFIX : press Shift N times (paged mode), screenshot each to PREFIX_i
. "$(dirname "$0")/env.sh"
for i in $(seq 1 $1); do xdotool keydown Shift_L; sleep 0.3; xdotool keyup Shift_L; sleep ${D:-4}; bash "$(dirname "$0")/shot.sh" $2_$i; done
