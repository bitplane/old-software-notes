# step.sh FILE-OF-COMMANDS : run drive commands against the running emulator
W=$HOME/work/cpc-dr-draw/w2; cd $W; D=169; . $W/kit/cpc-drive.sh; cpc_focus
key_() { xdotool keydown $1; sleep .14; xdotool keyup $1; sleep .14; }
mv_() { local i; for ((i=0;i<${1#-};i++)); do if [ ${1:0:1} = - ]; then key_ Left; else key_ Right; fi; done; for ((i=0;i<${2#-};i++)); do if [ ${2:0:1} = - ]; then key_ Up; else key_ Down; fi; done; sleep .5; }
pick() { tap space; sleep ${1:-3}; }
. scripts/pos.sh
. "$1"
