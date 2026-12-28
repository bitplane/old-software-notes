#!/bin/sh
# enter.sh TYPE_Y EASE_Y UNIT_Y NAME HEIGHT BUST WAIST HIP - fill in Sloper Definition for a
# womenswear sloper. Cadterns must be running with its window free (tutorial menu closed: "3 Program").
#   TYPE_Y: Skirt 221, Pant 237, Bodice 253, Blouse 269, Sheath 285
#   EASE_Y: Precise 325, Close 341, Gentle 357      UNIT_Y: in 389, cm 405
# Demo measurements of the Limited Version (the only ones it saves):
#   enter.sh 285 341 389 MiniMum 49 27 "20 1/2" "28 1/2"
# then on the Measurements folder: Waist to Hip 7 1/2, Hip ease 3 1/4.
U="$(dirname "$(readlink -f "$0")")/ui.sh"
"$U" click 11 59; sleep 2
"$U" click 287 165; "$U" click 280 "$1"; "$U" click 280 "$2"; "$U" click 280 "$3"
"$U" click 687 166; "$U" type "$4"; "$U" key Tab
shift 4
for v in "$@"; do "$U" type "$v"; "$U" key Tab; done
