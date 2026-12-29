# source: quiet = warp on, wait until the drive status stops changing, warp off
export DISPLAY=:148
W=$HOME/work/flexidraw-c64; S=$W/scripts
vw(){ xdotool search --name 'VICE \(C64SC\)' | tail -1; }
quiet(){ bash $S/dv.sh warp; last=; same=0
 for i in $(seq 1 45); do sleep 4; st=$(import -window $(vw) -crop 250x40+320+580 rgb:- | md5sum)
   if [ "$st" = "$last" ]; then same=$((same+1)); else same=0; fi; last=$st
   [ $i -ge ${1:-6} ] && [ $same -ge 4 ] && break; done
 bash $S/dv.sh warp w:3; }
full(){ import -window $(vw) $W/shots/$1.png; }
