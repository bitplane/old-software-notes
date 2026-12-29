# start WATT (needs installed prefix). timeout this inside the box.
W=$HOME/tmp/oc-learn-watt
. $W/scripts/x.sh
bash $W/scripts/run.sh wine "$W/pfx/drive_c/Program Files (x86)/Heron/WattDemo/Watt.exe"
sleep ${1:-12}
import -window root $W/shots/${2:-start}.png
