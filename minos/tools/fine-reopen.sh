#!/bin/bash
# reopen.sh NAME... - restart, open NAME.ids, picture r-NAME, then the exports asked of that name. Log: one line each.
. ~/work/minos/my/fine-lib.sh
WD=$W/box/pfx/drive_c/work
keep() { [ -e $WD/$1 ] && mv $WD/$1 $W/my/old/$1.$(date +%s); }
igs() { n=$1; shift; keep $n.igs; m f:TOP w:.5 "f:>IGS" w:.5 "$@" k:Return w:.6 k:Return w:1 t:$n w:.3 k:Return w:1.5; }
wrl() { n=$1; shift; keep $n.wrl; m f:VRML w:.6 "$@" k:Return w:.6 k:Return w:1.2 t:$n w:.3 k:Return w:2; }
ps() { local n=$1; keep $n.ps; if [ "$2" = color ]; then C="row:2 w:.4"; else C=; fi
  m f:PLOT w:.8 $C k:Return w:.6 k:Return w:.6 150,104 w:.6 t:zzplot.ps w:.8 k:Return w:2
  xdotool search --onlyvisible --name 'Print to File' >/dev/null 2>&1 || { echo "no print dialog $n"; return; }; m w:.5 150,104 w:.3 "t:C:\\work\\$n.ps" w:.5 k:Return w:2.5; }
up
for n in "$@"; do
  stop; start || { echo "FAIL start $n"; continue; }
  m rest:$n w:1 || { echo "NOOPEN $n"; continue; }
  shot r-$n
  case $n in
    line-base) ps $n; m z; igs $n T:-5,0;;
    line-red) ps $n color;;
    line-black-dashed|line-black-width-08|text-plate|text-symbols|hatch-hole) ps $n;;
    circle-one) ps $n; m z; igs $n T:15,0;;
    arc-over-half) ps $n; m z; igs $n T:-20,0;;
    everything) ps $n color;;
    arc-ccw) igs $n T:-20,0;;
    polyline-63) igs $n T:-31,-8;;
    point-one|units-inch) igs $n T:-5,0;;
    coords-fine) igs $n T:0,0;;
    curve-12-points) igs $n T:-20,-40;;
    solid-sphere) wrl $n C:-15,0;;
    solid-torus) wrl $n C:-25,0;;
    solid-pipe-round) wrl $n C:10,3;;
    solid-extrude-circle) m f:FRON w:.6; wrl $n N:0,20;;
    solid-extrude-string) m f:FRON w:.6; wrl $n N:10,12;;
  esac
  echo "done $n $(cd $WD; ls $n.ps $n.igs $n.wrl 2>/dev/null | tr '\n' ' ')"
done
down
