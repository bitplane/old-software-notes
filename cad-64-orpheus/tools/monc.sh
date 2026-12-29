# monc.sh "cmd" ... : run monitor commands, screenshot to shots/root.png, leave the monitor with x
W=$HOME/work/cad-64-orpheus; export DISPLAY=:142
win=$(xdotool search --name 'VICE \(C64SC\)' | tail -1); xdotool windowactivate --sync $win; xdotool keydown Alt_L; sleep .3; xdotool keydown h; sleep .3; xdotool keyup h Alt_L; sleep 3
m=$(xdotool search --onlyvisible --name 'VICE monitor' | tail -1); xdotool windowactivate --sync $m
for c in "$@"; do xdotool type --delay 60 -- "$c"; xdotool key Return; sleep 1.5; done; import -window root $W/shots/root.png
xdotool type --delay 90 'x'; xdotool key Return; sleep 1
