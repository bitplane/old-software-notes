# raise every installer dialog above the background, then screenshot $J/a.png
. "$(dirname "$0")/env.sh"; export DISPLAY=:$D
for W in $(xdotool search --onlyvisible --name "."); do n=$(xdotool getwindowname $W); case $n in Instal?tor|"") ;; *) xdotool windowraise $W; echo "$n";; esac; done
sleep 1; import -window root $J/a.png
