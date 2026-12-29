# usage: drv.sh NAME 'LINE|SECONDS' ...  ; '!key' taps a key; shot after each step
W=$HOME/work/cpc-cao-loriciels; cd $W; D=146; . $W/kit/cpc-drive.sh; cpc_focus
n=$1; shift; i=0
for a in "$@"; do i=$((i+1)); t=${a%|*}; s=${a##*|}
  case $t in '^'*) k=${t#^}; d=${k#*:}; k=${k%:*}; xdotool keydown $k; sleep $d; xdotool keyup $k; sleep $s;; '!'*) tap ${t#!}; sleep $s;; '') sleep $s;; '='*) typ "${t#=}"; sleep $s;; *) line "$t" $s;; esac
  shot shots/$n-$i.png; done
