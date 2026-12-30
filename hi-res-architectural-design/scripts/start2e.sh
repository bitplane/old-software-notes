# boot a 5.25in disk on an enhanced Apple IIe ; usage: start2e.sh DISK1 [DISK2]
W=$HOME/work/hires-arch
bash $W/scripts/stop.sh
media="-flop1 $1"; [ -n "$2" ] && media="$media -flop2 $2"
MACH=apple2ee RAM= SL4=1 MOPT="-gameio paddles $media" bash $W/scripts/start.sh
