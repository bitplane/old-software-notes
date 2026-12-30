# usage: boot.sh FLOP3 [FLOP4] ; boots unthrottled, leaves the machine at real speed
W=${W:-$HOME/work/apple2}
bash $W/scripts/stop.sh
rm -f $W/cfg/mouse.txt
MOPT=-nothrottle bash $W/scripts/start.sh "$1" "$2"
sleep ${BOOT:-25}
python3 -I $W/scripts/drive.py slow
