#!/bin/bash
# tools/box timeout 60 bash start.sh [program-disk] [data-disk]   (x128, 40 columns, display 225)
W=${W:-$HOME/work/home-designer-c128}; cd $W || exit 1
P=${1:-disks/work.d64}; DD=${2:-disks/data.d64}; D=225
[ -S /tmp/.X11-unix/X$D ] || { setsid Xvfb :$D -screen 0 1280x800x24 -nolisten tcp >xvfb.log 2>&1 & echo $! >xvfb.pid; sleep 1
  DISPLAY=:$D setsid openbox >openbox.log 2>&1 & echo $! >openbox.pid; sleep 1; }
printf '%s\n' '[Version]' ConfigVersion=3.9 '' '[C128]' KeySetEnable=1 \
  KeySet1North=65469 KeySet1South=65450 KeySet1West=65453 KeySet1East=65451 KeySet1Fire=65421 >vicerc
[ -f disks/data.d64 ] || c1541 -format "data,01" d64 disks/data.d64 >/dev/null
echo "$P $DD" >disks.txt
LANG=C.UTF-8 setsid ${SHOP:-$HOME/tmp/oldcad-data}/tools/sandbox --display $D $W -- bash $W/scripts/inner.sh $W "$W/$P" "$W/$DD" >vice.log 2>&1 </dev/null &
echo $! >vice.pid
