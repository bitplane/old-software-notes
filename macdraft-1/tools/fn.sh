S=$HOME/work/mac-two/scripts
act() { bash $S/act.sh "$@"; }
# MacDraft: draw NAME ACTIONS... : clear the window, draw, screenshot d_NAME, Save As NAME
clearall() { echo c:18,68 cmd:a s:1 cmd:e s:1; }
save() { echo menu:53,9,60,108 s:2 t:$1 k:Return s:4; }
mk() { n=$1; shift; act d_$n $(clearall) "$@" s:1; act x_$n $(save $n); }
