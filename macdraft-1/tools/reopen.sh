# reopen.sh NAME... : in a running MacDraft with no window, open each file, screenshot r_NAME, close
. $HOME/work/mac-two/scripts/fn.sh
for n in "$@"; do act zz cmd:o s:6 t:$n s:2 k:Return s:7 shot:r_$n c:13,30 s:2; done
