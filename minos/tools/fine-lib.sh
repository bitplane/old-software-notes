# source inside the box. Display 547, program in tools/sandbox. Functions: up, down, start, stop, m, drv
W=~/work/minos; S=${SHOP:?the workshop folder}/tools/sandbox; export DISPLAY=:547; cd $W
export WINEPREFIX=$W/box/pfx WINEDEBUG=-all
up() { [ -S /tmp/.X11-unix/X547 ] || { setsid Xvfb :547 -screen 0 1152x864x24 -nolisten tcp -extension MIT-SHM </dev/null >$W/xvfb.log 2>&1 & echo $! >$W/xvfb.pid; }
  for i in $(seq 50); do xdpyinfo >/dev/null 2>&1 && break; sleep .2; done
  setsid openbox --sm-disable </dev/null >$W/wm.log 2>&1 & echo $! >$W/wm.pid; sleep 1; }
start() { local sh=$(( $(date +%s) - $(date -u -d "1999-06-01 09:00" +%s) ))
  setsid $S --display 547 $W -- env LD_PRELOAD=$W/box/clock.so CLOCK_SHIFT=$sh TZ=UTC /opt/wine-stable/bin/wine start /wait /d 'C:\Program Files\Minos' mfw.exe </dev/null >$W/wine.log 2>&1 & echo $! >$W/app.pid
  for i in $(seq 80); do xdotool search --onlyvisible --name '^MINOS' >/dev/null 2>&1 && break; sleep .5; done
  xdotool search --onlyvisible --name '^MINOS' >/dev/null 2>&1 || { echo "did not start"; return 1; }; sleep 1.5; }
stop() { local p=$(cat $W/app.pid 2>/dev/null); [ -n "$p" ] && kill $p 2>/dev/null; for i in $(seq 40); do kill -0 $p 2>/dev/null || break; sleep .25; done; sleep .7; : >$W/app.pid; }
down() { stop; kill $(cat $W/wm.pid) 2>/dev/null; kill $(cat $W/xvfb.pid) 2>/dev/null; sleep 1; }
m() { bash $W/my/fine-m "$@"; }
shot() { import -window root +dither -colors 200 PNG8:$W/shots/$1.png; }
plot() { # plot NAME : PLOT to PostScript file work/NAME.ps
  m f:PLOT w:.8 k:Return w:.6 k:Return w:.6 150,104 w:.6 t:zzplot.ps w:.8 k:Return w:2
  xdotool search --onlyvisible --name 'Print to File' >/dev/null 2>&1 || { echo "no print dialog"; return 1; }; m w:.5 150,104 w:.3 "t:C:\\work\\$1.ps" w:.5 k:Return w:2.5; ls -l box/pfx/drive_c/work/$1.ps; }
pts() { xdotool key n; sleep .35; local q x y z; for q in "$@"; do IFS=, read -r x y z <<<"$q"; xdotool type --delay 12 -- "X$x,Y$y,Z$z"; xdotool key Return; sleep .15; done; sleep .4; }
