#!/bin/bash
# edit-menu.sh : Edit menu and Revert to Saved on mixed.lnd (open, saved). Sheet $OC_W/shots/edit-sheet.png.
G="$(dirname "$(readlink -f "$0")")/g.py"; W=${OC_W:-$HOME/tmp/oc-try-landscape-3d-btw}
m() { "$G" click 64 31 : sleep 1 : click 130 $1 : sleep ${2:-2}; }
"$G" click 500 140 : sleep 1; "$G" click 525 160 : sleep 1; m 55; "$G" shot edit-1cut
"$G" key ctrl+v : sleep 3 : shot edit-2paste
"$G" key Delete : sleep 3 : shot edit-3delkey
m 134; "$G" shot edit-4selall
"$G" click 660 130 : sleep 1 : click 330 170 : sleep 1; m 170; "$G" shot edit-5mark
