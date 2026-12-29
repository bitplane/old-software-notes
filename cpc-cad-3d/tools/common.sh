# source inside the box. CAD 3D helpers for Caprice32.
W=$HOME/tmp/oc-JOB; cd $W
D=${D:-155}; . $W/kit/cpc-drive.sh
boot() { bash $W/kit/cpc-start.sh JOB $D prog.dsk data.dsk; cpc_focus; line 'run"dim' 14; tap space; sleep 2; tap 2; sleep 27; }
# move KEY N : N short taps of a cursor key (about 1-2 drawing units each)
s() { for ((i=0;i<$2;i++)); do xdotool keydown $1; sleep .02; xdotool keyup $1; sleep .07; done; sleep .5; }
k() { tap $1; sleep ${2:-1.5}; }        # one key, then wait
val() { typ "$1"; tap Return; sleep 1; }   # a numeric answer
h() { xdotool keydown $1; sleep ${2:-.5}; xdotool keyup $1; sleep ${3:-2}; }   # held key (needed in rectify mode and some loops)
treat() { h t .4 2; for v in "$@"; do val "$v"; done; sleep 6; }          # FACTOR ALFA BETA GAMMA INCX INCY INCZ (after E)
newplane() { k n 4; h e .6 3; }                                            # N, keep the points, E (End)
save() { k s 8; val "$1"; val 01/01/86; val 12.00; val cad; sleep 14; }    # from the general menu
borra() { k b 2; val s; sleep 8; }                                         # erase all: back to CREACION CARGA
val() { local i c; for ((i=0;i<${#1};i++)); do c=${1:i:1}; typ "$c"; sleep .15; done; sleep .2; tap Return; sleep 1.2; }   # slower: no lost digits
quad() { k c 2; s Left 20; s Up 20; k f; s Right 40; k u; s Down 40; k u; s Left 40; k u; k e 3; }
tap() { local x; for x in "$@"; do xdotool keydown "$x"; sleep .12; xdotool keyup "$x"; sleep .12; done; }
val() { typ "$1"; sleep .2; tap Return; sleep 1.5; }
