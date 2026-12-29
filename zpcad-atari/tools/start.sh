# run as: tools/box bash ~/work/zpcad-atari/scripts/start.sh   (starts Xvfb :129 and Hatari, leaves both running)
W=$HOME/work/zpcad-atari; S=~/oldcad-data; mkdir -p $W/shots $W/st $W/scripts; cd $W
if [ ! -d st/zpcad ]; then   # first time: CAD.TOS on PD disk 398 is a self-extracting LZH archive
  mkdir -p unpack; cp $S/programs/zpcad-atari/original/PDATS398.msa unpack/disk.msa
  (cd unpack && hmsa disk.msa >/dev/null && MTOOLS_SKIP_CHECK=1 mcopy -n -i disk.st '::CAD.TOS' .) && (cd st && lha xq ../unpack/CAD.TOS)
fi
if ! DISPLAY=:129 xdpyinfo >/dev/null 2>&1; then
  setsid Xvfb :129 -screen 0 1280x800x24 -nolisten tcp -extension GLX >xvfb.log 2>&1 & echo $! >xvfb.pid; sleep 1
fi
ROM=$(ls $S/programs/st-cad-kidron/setup/emutos/emutos-512k-1.4/etos512us.img)
setsid $S/tools/sandbox --display 129 $W -- env SDL_VIDEODRIVER=x11 SDL_AUDIODRIVER=dummy hatari --confirm-quit off --tos $ROM \
  --machine st --memsize 4 --monitor mono --sound off --mousewarp off --statusbar off --drive-led off --window --zoom 1 --borders off \
  --frameskips 0 --fastfdc on --harddrive $W/st --printer $W/printer.out --rs232-in /dev/null --rs232-out $W/serial.out \
  --auto 'C:\ZPCAD\ZPCAD.PRG' >hatari.log 2>&1 & echo $! >sandbox.pid
for i in $(seq 50); do w=$(DISPLAY=:129 xdotool search --onlyvisible --class hatari 2>/dev/null | head -1); [ -n "$w" ] && break; sleep .2; done
DISPLAY=:129 xdotool windowmove $w 100 100 windowfocus $w
sleep 12; DISPLAY=:129 import -window root -crop 640x400+100+100 +repage shots/boot.png
