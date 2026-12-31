# start.sh - hidden display and one boxed RPCEmu (RISC OS 4.02, 1280x1024), no network; RiscCAD on the icon bar. Leaves it paused.
. "$(dirname "$0")/env.sh"; cd $W
if ! xdpyinfo -display :$N >/dev/null 2>&1; then
  setsid Xvfb :$N -screen 0 1280x1050x24 -nolisten tcp </dev/null >xvfb.log 2>&1 & echo $! >xvfb.pid
  for i in $(seq 50); do xdpyinfo -display :$N >/dev/null 2>&1 && break; sleep .2; done
fi
p=$(cat emu.pid 2>/dev/null); [ -n "$p" ] && kill -0 $p 2>/dev/null && { echo "already running $p"; exit 1; }
cat > "rpc4/hostfs/!Boot,feb" <<B
| start file for the RiscCAD scripts (RISC OS 4.02)
Set Wimp\$ScrapDir HostFS::HostFS.\$.Scrap
Set Wimp\$Scrap HostFS::HostFS.\$.Scrap.ScrapFile
Set D HostFS::HostFS.\$.D
LoadModeFile HostFS::HostFS.\$.mdf
WimpMode X1280 Y1024 C256
Desktop -File HostFS::HostFS.\$.DeskF
B
{ for a in Library Templates Patterns; do echo "Filer_Boot HostFS::HostFS.\$.Work.!$a"; done; echo "Filer_Run HostFS::HostFS.\$.Work.!RiscCAD"; } > "rpc4/hostfs/DeskF,feb"
LD_LIBRARY_PATH=$W/root/usr/lib/x86_64-linux-gnu:$W/root/usr/lib/x86_64-linux-gnu/pulseaudio \
  setsid timeout -k 5 ${SECS:-28800} $SHOP/tools/sandbox --display $N $W -- env QT_QPA_PLATFORM=xcb sh -c "cd rpc4 && exec ./rpcemu-recompiler" </dev/null >emu.log 2>&1 &
echo $! >emu.pid
for i in $(seq 30); do sleep .5; kill -0 $(cat emu.pid) 2>/dev/null || { echo died; tail -20 emu.log; exit 1; }
  w=$(DISPLAY=:$N xdotool search --onlyvisible --name RPCEmu 2>/dev/null | tail -1); [ -n "$w" ] && break; done
sleep 1; DISPLAY=:$N xdotool windowmove $w 0 0 windowfocus $w; echo "300 300" > pos.txt; echo "window $w emu $(cat emu.pid) xvfb $(cat xvfb.pid)"
sleep ${BOOT:-25}
DISPLAY=:$N import -window root shots/boot.png; python3 $SHOP/tools/pause $(basename $W) >/dev/null
