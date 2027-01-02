# m.sh SHOT ACTION... (DISPLAY 540). Actions (guest pixels 640x480):
#  at:X,Y move  pt:X,Y move+click  menu:Y click the side menu at row Y  rc:X,Y right click
#  t:TEXT type+Enter  k:KEYSYM  kc:TEXT type w/o Enter  s:SECS  shot:NAME  full:NAME
W=${W:?set W to the work folder}; D=${D:-540}
export DISPLAY=:$D
list(){ echo $1; local c; for c in $(ps -o pid= --ppid $1); do list $c; done; }
ALL=$(list $(cat $W/dosbox.pid)); kill -CONT $ALL 2>/dev/null
Wn=$(xdotool search --name DOSBox-X | head -1); xdotool windowactivate --sync $Wn 2>/dev/null
shot=$1; shift
snap(){ import -window root -crop 640x480+192+201 +repage $W/shots/$1.png; }
go(){ local hx=$((192+($1*1000+422)/845)); [ $hx -gt 831 ] && hx=831; xdotool mousemove $hx $((233+$2)) sleep 0.25; }
clk(){ xdotool mousedown $1 sleep 0.15 mouseup $1; }
for a in "$@"; do
  v=${a#*:}
  case $a in
    raw:*) xdotool mousemove ${v%,*} ${v#*,} sleep 0.3;;
    at:*) go ${v%,*} ${v#*,};;
    pt:*) go ${v%,*} ${v#*,}; clk 1;;
    rc:*) go ${v%,*} ${v#*,}; clk 3;;
    menu:*) go 592 $v; clk 1; sleep 0.5;;
    click) clk 1;;
    rclick) clk 3;;
    t:*) xdotool type --delay 80 -- "$v"; sleep 0.2; xdotool key Return;;
    kc:*) xdotool type --delay 80 -- "$v";;
    k:*) xdotool key $v;;
    s:*) sleep $v;;
    shot:*) sleep 1; snap $v;;
    full:*) sleep 1; import -window root $W/shots/$v.png;;
  esac
  sleep 0.35
done
sleep 0.8
snap $shot
kill -STOP $ALL 2>/dev/null
