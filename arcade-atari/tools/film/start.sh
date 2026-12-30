#!/bin/bash
# tools/box bash start.sh   - Xvfb :$N + Hatari (ST, 4 MB, mono 640x400, EmuTOS 1.3).
# C: = WORK/st (program folder in C:\ARCADE; drawings are saved there). No floppy.
W=${WORK:-~/work/arcade-atari}
N=${N:-128}
S=${SHOP:-~/oldcad-data}
ROM=$S/shared/emutos/original/emutos/x/emutos-1024k-1.3/etos1024k.img
mkdir -p "$W/shots" "$W/home" "$W/st"; cd "$W" || exit 1
if [ ! -d st/ARCADE ]; then
  MTOOLS_SKIP_CHECK=1 mcopy -s -n -i "$S/programs/arcade-atari/original/Poolware 2366 (19xx)(Poolware).st" ::ARCADE st/
  # the settings files name A:\ARCADE; point them at the hard disk (same length)
  python3 -I -c 'import glob,sys
for p in ["st/ARCADE/ARCADE.PFD"]+glob.glob("st/ARCADE/DEMO/ZEICH/*.ZNG"):
    d=open(p,"rb").read(); open(p,"wb").write(d.replace(b"A:\\ARCADE",b"C:\\ARCADE"))'
fi
if ! DISPLAY=:$N xdpyinfo >/dev/null 2>&1; then
  setsid Xvfb :$N -screen 0 640x400x24 -nolisten tcp -extension GLX >xvfb.log 2>&1 &
  echo $! > xvfb.pid; sleep 1
fi
rm -f hatari.fifo; touch hatari.cfg
setsid $S/tools/sandbox --display $N "$W" -- hatari --configfile "$W/hatari.cfg" --tos "$ROM" \
  --machine st --memsize 4 --monitor mono --sound off --confirm-quit off --fullscreen --zoom 1 \
  --statusbar off --drive-led off --mousewarp off --fastfdc on --printer "$W/printer.out" \
  --rs232-in /dev/null --rs232-out "$W/plotter.out" --avi-vcodec png --png-level 3 --avi-file "$W/rec.avi" --cmd-fifo "$W/hatari.fifo" \
  --harddrive "$W/st" --auto 'C:\ARCADE\ARCADE.PRG' >hatari.log 2>&1 &
echo $! > hatari.pid
