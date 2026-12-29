#!/bin/bash
# tools/box bash .../scripts/drive.sh ACTION...   actions, in order:
#   k:KEYSYM[*N]  held key press N times     t:text  type text (lower case, digits, space)    w:SECONDS
#   s:NAME  screenshot of the C64 screen to shots/NAME.png      warp  toggle warp      quit  Alt+Q
export DISPLAY=:160; W=$HOME/work/input-cad-c64; cd "$W"; mkdir -p shots
win=$(xdotool search --name 'VICE \(C64SC\)' | head -1); xdotool windowfocus $win; sleep .2
press(){ xdotool keydown "$1"; sleep .12; xdotool keyup "$1"; sleep .15; }
for a in "$@"; do case $a in
  k:*) r=${a#k:}; n=1; [[ $r == *\** ]] && { n=${r##*\*}; r=${r%\**}; }; for ((i=0;i<n;i++)); do press "$r"; done;;
  p:*) r=${a#p:}; n=1; [[ $r == *\** ]] && { n=${r##*\*}; r=${r%\**}; }; for ((i=0;i<n;i++)); do xdotool keydown "$r"; sleep .045; xdotool keyup "$r"; sleep .5; done;;
  q:*) r=${a#q:}; n=1; [[ $r == *\** ]] && { n=${r##*\*}; r=${r%\**}; }; for ((i=0;i<n;i++)); do xdotool keydown "$r"; sleep .02; xdotool keyup "$r"; sleep .6; done;;
  nowarp) g=$(import -window root -crop 1x1+215+650 txt:- | tail -1); [[ $g == *"#00"* || $g == *"(0,2"* ]] && { xdotool keydown Alt_L key w keyup Alt_L; sleep .5; };;
  t:*) s=${a#t:}; for ((i=0;i<${#s};i++)); do c=${s:i:1}; case $c in " ") c=space;; ".") c=period;; ",") c=comma;; "-") c=minus;; esac; press $c; done;;
  w:*) sleep ${a#w:};;
  s:*) import -window $win -crop 720x544+0+0 shots/${a#s:}.png;;
  warp) xdotool keydown Alt_L key w keyup Alt_L; sleep .3;;
  quit) xdotool keydown Alt_L; sleep .1; xdotool keydown q; sleep .1; xdotool keyup q keyup Alt_L; sleep 3;;
esac; done
