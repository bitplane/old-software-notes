D=${WORKSHOP:-$HOME/tmp/workshop}; W=~/work/3d-zeichnen-atari-data
if ! DISPLAY=:426 xdpyinfo >/dev/null 2>&1; then
  setsid Xvfb :426 -screen 0 1280x800x24 -nolisten tcp >$W/run2/xvfb.log 2>&1 &
  echo $! > $W/run2/xvfb.pid; sleep 1
fi
setsid $D/tools/sandbox --display 426 $W -- env SDL_AUDIODRIVER=dummy SDL_VIDEODRIVER=x11 /usr/bin/hatari --confirm-quit off \
  --tos $D/programs/st-cad-kidron/setup/emutos/emutos-512k-1.4/etos512us.img --machine st --memsize 4 --monitor mono --sound off --mousewarp off \
  --statusbar off --drive-led off --window --zoom 1 --borders off --frameskips 0 --fastfdc on \
  --harddrive $W/c2 --auto 'C:\GFABASRO.PRG' >$W/run2/hatari.log 2>&1 &
echo $! > $W/run2/hatari.pid
sleep 22
DISPLAY=:426 xdotool search --onlyvisible --class hatari 2>/dev/null | head -1 | while read w; do DISPLAY=:426 xdotool windowmove $w 0 0 windowfocus $w; done
timeout 40 python3 -I $W/s2/drive.py home c:263,214 w:1 k:Return w:12 home m:300,150 w:1 c:300,150 w:2 s:started
kill -STOP -- -$(cat $W/run2/hatari.pid)
