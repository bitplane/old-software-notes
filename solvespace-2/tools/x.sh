#!/bin/bash
# Drive the hidden display. Run with tools/box. Each argument is one step:
#  "c X Y" click, "cc X Y" double click, "r X Y" right click, "m X Y" move, "d X1 Y1 X2 Y2 [BUTTON]" drag,
#  "wh X Y up|down N" wheel, "k KEYS", "t TEXT", "w SECONDS", "sa NAME" File > Save As under NAME, "ex MENU_Y FILE" File > an Export command, "s NAME" screenshot to $W/shots/NAME.png, "l" list windows.
export DISPLAY=:${DISP:-114}
W=${W:-$HOME/work/solvespace-2}
for a in "$@"; do
    read -r cmd rest <<< "$a"; set -- $rest
    case $cmd in
        c) xdotool mousemove $1 $2; sleep .25; xdotool click 1; sleep .4;;
        cc) xdotool mousemove $1 $2; sleep .25; xdotool click --repeat 2 --delay 120 1; sleep .5;;
        r) xdotool mousemove $1 $2; sleep .25; xdotool click 3; sleep .5;;
        m) xdotool mousemove $1 $2; sleep .25;;
        d) b=${5:-1}; xdotool mousemove $1 $2; sleep .25; xdotool mousedown $b; sleep .2
           xdotool mousemove $(( ($1+$3)/2 )) $(( ($2+$4)/2 )); sleep .2; xdotool mousemove $3 $4; sleep .3; xdotool mouseup $b; sleep .4;;
        wh) xdotool mousemove $1 $2; b=4; [ $3 = down ] && b=5; xdotool click --repeat $4 --delay 100 $b; sleep .5;;
        k) xdotool key --clearmodifiers $rest; sleep .5;;
        t) xdotool type --delay 80 -- "$rest"; sleep .4;;
        w) sleep $1;;
        ex) xdotool mousemove 15 11 click 1; sleep .6; xdotool mousemove 60 $1 click 1; sleep 1.2; xdotool type --delay 40 -- "$2"; sleep .3; xdotool key Return; sleep 1.5
            if xdotool search --onlyvisible --name "^Error$" >/dev/null; then xdotool mousemove 614 440 click 1; sleep 1; fi;;
        sa) xdotool mousemove 15 11 click 1; sleep .6; xdotool mousemove 43 99 click 1; sleep 1.2; xdotool type --delay 40 -- "$1"; sleep .3; xdotool key Return; sleep 1
            if xdotool search --onlyvisible --name "^Error$" >/dev/null; then xdotool mousemove 614 440 click 1; sleep 1; fi;;
        s) sleep .3; import -window root "$W/shots/$1.png";;
        l) for i in $(xdotool search --onlyvisible --name . ); do echo "$i $(xdotool getwindowname $i) $(xdotool getwindowgeometry $i | tr '\n' ' ')"; done;;
    esac
done
