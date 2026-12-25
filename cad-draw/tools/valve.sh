#!/bin/bash
# valve.sh - practice drawing 2, by mouse at normal hand speed: half a valve body in brass, mirrored and hatched, a washer, a dimension and a label
. $HOME/tmp/cad-draw-learn/tools/lib.sh; . tools/hand.sh; . tools/plans.sh
see() { import -window root PNG8:shots/$1.png; }
colour() { hs 410,73; want 430x350; [ "$2" ] && hs 631,415; hs 635,618; want 400x420; IFS=, read -r r g b <<<"$1"; hs 602,391; xdotool key Home shift+End; ht $r; xdotool key Tab; ht $g; xdotool key Tab; ht $b; hs 780,545; want 430x350; hs 794,590; gone; clock "colour $1"; }
draw=163; fresh; T0=$(date +%s.%N)
colour 90,75,30 both
mn Design.Outline; hc 60,-60; want 360x190; xdotool key p; gone; sleep .5; hc 95,-60 95,-95 80,-110 80,-150 60,-150 60,-125 45,-125 45,-85 60,-85; hr; see v1; [ "$(box)" = 370x250 ] && xdotool key a; sleep .6; clock "half the body"
mn Selection.Select; hc 60,-70; xdotool key 73; sleep .4; mn Shape.Reflect.Line; hc 105,-50 105,-160; sleep .6; xdotool key 73; clock "mirrored, with F7 for a copy"; see v2
mn Selection.Select; hc 150,-70; see v2b; mn Special.Hatch.Union; sleep .6; clock "hatched"; see v3
colour 10,10,10; mn Draw.Rectangle; hc 88,-112 122,-122; clock "washer"; colour 60,80,100; hc 80,-122 130,-150; clock "water"
mn Special.Dimension.Distance; hc 80,-150 130,-150 105,-170 105,-168; clock "dimension"
mn Design.LineEditor; want 460x250; ht "Washer"; hs 599,473; xdotool key Home shift+End; ht 6; hs 709,580; gone; hc 150,-112; mn Special.DimLine.Straight; hc 148,-116 120,-117; clock "label and arrow"; mn Selection.AreaDeselect.All; see v4; echo "box $(box)"
