# helpers for driving WATT on :181 (source in the box)
export DISPLAY=:181
W=$HOME/tmp/oc-learn-watt; S=$W/shots
c(){ xdotool mousemove $1 $2; sleep 0.3; xdotool click ${3:-1}; sleep ${D:-1.2}; }
others(){ for w in $(xdotool search --onlyvisible --name . 2>/dev/null); do n=$(xdotool getwindowname $w); case $n in "Watt - "*|"Watt Mechanism Design Tool") ;; *) echo $w;; esac; done; }
# top NAME: bring any dialog to the front, record its title and picture it
top(){ sleep 1; for w in $(others); do xdotool windowactivate --sync $w 2>/dev/null; xdotool windowraise $w; echo "$1: '$(xdotool getwindowname $w)' $(xdotool getwindowgeometry $w | tail -2 | tr -d '\n')"; done; sleep 0.7; import -window root $S/$1.png; }
esc(){ for _n in 1 2 3; do [ -z "$(others)" ] && break; xdotool key Escape; sleep 1; done; [ -z "$(others)" ] || echo "STILL OPEN $(others)"; }
