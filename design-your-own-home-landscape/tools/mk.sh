# usage: mk.sh NAME STEP... : New drawing (default house), run STEPs, Save As NAME, screenshot NAME
W=$HOME/work/dyoh-land; n=$1; shift
bash $W/scripts/d.sh "k Alt_L+n" fast "w 4" slow "c 248 360" fast "w 5" slow "$@" "p 120 51" "w 2" "r 147 189" fast "w 3" slow "t $n" "k Return" fast "w 6" slow "s $n"
