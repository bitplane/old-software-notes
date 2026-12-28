#!/bin/bash
# shot.sh NAME [WxH+X+Y] -> $PM_WORK/shots/NAME.png
. "$(dirname "$0")/env.sh"
if [ -n "$2" ]; then
    import -window root -crop "$2" +repage "$PM_WORK/shots/$1.png"
else
    import -window root "$PM_WORK/shots/$1.png"
fi
echo "$PM_WORK/shots/$1.png"
