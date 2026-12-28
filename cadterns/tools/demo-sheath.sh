#!/bin/sh
# demo-sheath.sh - with Cadterns running and the tutorial menu closed ("3 Program"), make the sheath
# the Limited Version accepts (name MiniMum, the tutorial's measurements) and show its preview.
D="$(dirname "$(readlink -f "$0")")"; U="$D/ui.sh"
"$D/enter.sh" 285 341 389 MiniMum 49 27 "20 1/2" "28 1/2"
"$U" click 182 89; sleep 2                                   # Measurements folder
"$U" dclick 448 341; "$U" key Home shift+End; "$U" type "7 1/2"    # Waist to Hip
"$U" dclick 726 189; "$U" key Home shift+End; "$U" type "3 1/4"    # Hip ease
"$U" key Tab; "$U" click 306 89; sleep 4                     # Sloper Preview folder
