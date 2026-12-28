#!/bin/sh
# v4sheath.sh - Cadterns 4.0G LV in Windows 3.1 (dos.sh work): from the Program Manager
# with the CADTERNS group open, start it, pick "Program", File>New and enter the demo
# sheath. Leaves the Sloper Preview showing.
U="$(dirname "$(readlink -f "$0")")/ui.sh"
$U pdclick 200 215; sleep 10          # "Cadterns LV 4.0" icon
$U pclick 428 414; sleep 6            # 3 Program - trial use
$U pclick 19 27; sleep 1; $U pclick 30 46; sleep 5      # File > New
$U pclick 250 129; sleep 1            # Womenswear
$U pclick 232 249; $U pclick 222 297; $U pclick 209 345 # Sheath, Close, in
$U pclick 576 131; $U type MiniMum
for v in 49 27 '20 1/2' '28 1/2'; do $U key Tab; $U type "$v"; done; $U key Tab
$U pclick 185 54; sleep 3             # Measurements tab
for f in '360 306 7 1/2' '572 154 3 1/4'; do
  set -- $f; x=$1 y=$2; shift 2
  $U pclick $x $y; $U key End BackSpace BackSpace BackSpace BackSpace BackSpace BackSpace BackSpace; $U type "$*"
done
$U key Tab; $U pclick 309 54; sleep 6 # Sloper Preview tab
