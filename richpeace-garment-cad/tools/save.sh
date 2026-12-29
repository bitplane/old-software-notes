# in the box: save.sh NAME  -> Save As (Ctrl+A) C:\t\NAME
export DISPLAY=:112
xdotool key ctrl+a; sleep 1.5; xdotool key End shift+Home; sleep 0.3; xdotool type --delay 40 "C:\\t\\$1"; sleep 0.5; xdotool key Return; sleep 1.5
