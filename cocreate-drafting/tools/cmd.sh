#!/bin/bash
# inside tools/box: cmd.sh NAME 'ME10 input line' ...  types each line into the command line, then screenshot NAME.
# A line "@x,y" clicks there instead (screen pixels, a pick in the drawing), "@@x,y" moves there, "!Key" presses a key.
T=$(cd "$(dirname "$0")" && pwd); . $T/env.sh
n=$1; shift
xdotool mousemove 900 940 click 1; sleep 0.3
for a in "$@"; do
  case $a in
    @@*) p=${a#@@}; xdotool mousemove ${p%,*} ${p#*,};;
    @*)  p=${a#@}; xdotool mousemove ${p%,*} ${p#*,} click 1;;
    !*)  xdotool key "${a#!}";;
    sleep*) $a;;
    *)   xdotool mousemove 900 940 click 1; sleep 0.2; xdotool type --delay 20 -- "$a"; xdotool key Return;;
  esac
  sleep ${ME_PAUSE:-0.6}
done
bash $T/shot.sh $n
