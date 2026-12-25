# lib.sh - building blocks for drawings in CAD/DRAW, typed to exact millimetres; source it on the emulator machine
cd $HOME/tmp/cad-draw-learn; export DISPLAY=:491 PATH=$HOME/tmp/cad-draw-learn/tools:$PATH
M() { m "$@" || { echo "stopped at: $*" >&2; exit 1; }; }
box() { xwininfo -root -tree | grep '"winevdm.exe"' | grep -v -E 'Default IME|1x1|1288x968' | head -1 | grep -oE '[0-9]+x[0-9]+[+-]' | head -1 | tr -d '+-'; }   # size of the open box
want() { local i; for i in $(seq 40); do [ "$(box)" = "$1" ] && { sleep .15; return 0; }; sleep .1; done; echo "box $1 never came (have $(box))" >&2; exit 1; }
gone() { local i; for i in $(seq 40); do [ "$(box)" = "${1:-}" ] && { sleep .1; return 0; }; sleep .1; done; echo "box $(box) stayed" >&2; exit 1; }
C() { mn $1 || exit 1; }
P() { local a=(); for q in "$@"; do a+=("p:$q"); done; M "${a[@]}"; }          # points
tool() { C $1; shift; P "$@"; }                                               # tool, then points
done_() { M r:1000,800; want 380x120; M k:y; gone; }            # right click ends a chain, and Yes keeps it
rgb() { want 400x420; IFS=, read -r r g b <<<"$1"; M 602,391 k:Home k:shift+End t:$r 680,391 k:Home k:shift+End t:$g 761,391 k:Home k:shift+End t:$b; M 780,545; }
params() { local w s; C View.Parameters; want 430x350; for w in "$@"; do case $w in          # words: opaque clear frame fill both width:N style:N line:r,g,b fg:r,g,b bg:r,g,b pat:N
  opaque) M 471,385;; clear) M 471,405;; frame) M 631,375;; fill) M 631,395;; both) M 631,415;;
  width:*) M 595,497; want 380x320; M k:Home k:shift+End "t:${w#*:}" k:Return; gone 430x350;;
  style:*) M 630,473; want 380x320; s=(636,440 636,460 726,460 636,480 726,480 636,500 726,500 636,520 726,520 636,540 726,540); M ${s[${w#*:}]} k:Return; gone 430x350;;
  line:*) M 581,522; rgb ${w#*:}; gone 430x350;; fg:*) M 635,596; rgb ${w#*:}; gone 430x350;; bg:*) M 635,618; rgb ${w#*:}; gone 430x350;;
  pat:*) M 630,573; want 270x290; M 565,$((385+20*${w#*:})) k:Return; gone 430x350;; *) echo "what is $w" >&2; exit 1;; esac; done; M 794,590; gone; }
pic() { M m:1100,30 k:space w:.7 z:${2:-1280x960+0+0}:$1; }
save() { C File.SaveAs; want 420x340; M 620,496 w:.6 "t:$1" k:Return w:.8; f=$(ls w | grep -i "^$1\.mpg$"); [ "$f" ] && [ -s "w/$f" ] || { echo "not saved: $1" >&2; exit 1; }; echo "$1 $(stat -c %s "w/$f")"; }
fresh() { local i t; for t in 1 2 3; do [ "$(mine)" ] && stop; BOOT=1 go "$@" >/dev/null; for i in $(seq 100); do [ "$(box)" = 480x380 ] && break; sleep .2; done; sleep .5; [ "$(box)" = 480x380 ] && { M 640,645; gone; return 0; }; done; echo "cannot start" >&2; exit 1; }
# steps TOOL POINTS... - what the status bar asks for before each point
steps() { local i n=${1//./_}; C $1; shift; i=0; import -window root -crop 574x15+3+49 +repage PNG8:shots/st0.png; l=(shots/st0.png); for q in "$@"; do i=$((i+1)); p "$q"; import -window root -crop 574x15+3+49 +repage PNG8:shots/st$i.png; l+=(shots/st$i.png); done; convert "${l[@]}" -append -bordercolor red -border 2 PNG8:shots/steps-$n.png; for i in 1 2 3 4 5 6 7; do xdotool key Escape; sleep .05; done; }
p() { m p:$1; }
