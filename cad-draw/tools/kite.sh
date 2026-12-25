#!/bin/bash
# kite.sh - practice drawing 1, by mouse at normal hand speed: a kite of coloured panels, 90 cm wide and 140 cm high, at 1:10
. $HOME/tmp/cad-draw-learn/tools/lib.sh; . tools/hand.sh
see() { import -window root PNG8:shots/$1.png; }
draw=163; view=80; fresh; T0=$(date +%s.%N)
colour() { hs 410,73; want 430x350; [ "$2" ] && hs 631,415; hs 635,618; want 400x420; IFS=, read -r r g b <<<"$1"; hs 602,391; xdotool key Home shift+End; ht $r; xdotool key Tab; ht $g; xdotool key Tab; ht $b; hs 780,545; want 430x350; hs 794,590; gone; clock "colour $1"; }
hm $view $((view+20)) 134; want 350x270; hs 534,577; xdotool key Home shift+End; ht 1; hs 634,577; xdotool key Home shift+End; ht 10; hs 754,550; want 380x120; clock "scale 1:10, warned about the grid"; see k1; xdotool key e; want 440x370; see k2; hs 474,403; xdotool key Home shift+End; ht 50; hs 474,503; xdotool key Home shift+End; ht 50; hs 699,640; gone; clock "grid 50 mm"
colour 90,20,10 both; hm $draw $((draw+20)) 91; hc 105,-30 60,-75 105,-75; clock "panel 1"
colour 100,80,0; hc 105,-30 150,-75 105,-75; clock "panel 2"
colour 0,40,70; hc 60,-75 105,-75 105,-170; clock "panel 3"
colour 0,60,40; hc 150,-75 105,-75 105,-170; clock "panel 4"
see k3
hs 410,73; want 430x350; hs 631,375; hs 595,497; want 380x320; xdotool key Home shift+End; ht 0.7; xdotool key Return; gone 430x350; hs 794,590; gone; clock "outline only, 0.7 mm"
hm $draw $((draw+20)) 57; hc 105,-30 105,-170 60,-75 150,-75; clock "two spars"
hm $draw $((draw+20)) 304; hc 105,-170 95,-190 125,-200 105,-220; hr; [ "$(box)" ] && xdotool key y; sleep .5; clock "tail"; see k4
hm 392 412 256; see k5m
echo "$(box)"
