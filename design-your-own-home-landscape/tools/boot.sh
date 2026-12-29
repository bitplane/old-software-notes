# usage: boot.sh [PRINTFILE] ; start, open the disk, start Landscape; leaves MAME paused
W=$HOME/work/dyoh-land
[ -n "$1" ] && export MOPT="-printer null_modem -bitb $1"
bash $W/scripts/start.sh
bash $W/scripts/d.sh "w 2" "dc 590 172" "w 12" "dc 118 155" fast "w 90" slow "s booted"
