# quit VICE with Alt+Q, start again from disk.d64, wait for the editor (warp)
W=$HOME/work/cad-64-orpheus; export DISPLAY=:142
win=$(xdotool search --name 'VICE \(C64SC\)' | tail -1)
[ -n "$win" ] && { xdotool windowfocus $win; xdotool keydown Alt_L key q keyup Alt_L; sleep 2; }
kill -0 $(cat $W/vice.pid) 2>/dev/null && { echo "still running after Alt+Q"; kill $(cat $W/vice.pid); sleep 1; }
bash $W/scripts/start.sh; bash $W/scripts/drive.sh w:3 warp w:25 warp w:2
