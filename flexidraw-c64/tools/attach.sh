# attach.sh IMAGE - attach a disk image to drive 8 (Alt+8 file dialog). Checks that the dialog closed.
export DISPLAY=:148; W=${FLEXW:-$HOME/work/flexidraw-c64}; win=$(xdotool search --name 'VICE \(C64SC\)' | tail -1); xdotool windowfocus $win
xdotool keydown Alt_L; sleep .2; xdotool keydown 8; sleep .2; xdotool keyup 8; xdotool keyup Alt_L; sleep 2
xdotool key ctrl+l; sleep 1; xdotool key ctrl+a; sleep .3; xdotool type --delay 90 "$1"; sleep 1.5; xdotool key Return; sleep 2
import -window root $W/shots/attach.png
xdotool search --name 'Attach a disk image' >/dev/null 2>&1 && echo "attach dialog still open?"; true
