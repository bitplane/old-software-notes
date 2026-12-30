#!/bin/bash
# session.sh start TAKE | stop - run inside tools/box. Starts Xvfb :332 and, sandboxed, Hatari with Free_Dee, recording takes/TAKE.avi in emulated time.
W=$(cd "$(dirname "$0")/.." && pwd)
SHOP=~/oldcad-data
N=332
cd "$W" || exit 1
stop() {
    for f in hatari.pid xvfb.pid; do
        [ -f $f ] || continue
        p=$(cat $f); kill $p 2>/dev/null
        for i in $(seq 50); do kill -0 $p 2>/dev/null || break; sleep .2; done
        kill -9 $p 2>/dev/null
        rm -f $f
    done
}
case $1 in
stop) stop;;
start)
    stop
    rm -f hatari.fifo position; rm -f "$W/takes/$2.avi"; echo "$W/takes/$2.avi" >take
    setsid timeout 10800 Xvfb :$N -screen 0 1280x800x24 -nolisten tcp >xvfb.log 2>&1 </dev/null &
    echo $! >xvfb.pid
    for i in $(seq 100); do DISPLAY=:$N xdpyinfo >/dev/null 2>&1 && break; sleep .2; done
    setsid timeout 10800 "$SHOP/tools/sandbox" --display $N "$W" -- env SDL_RENDER_DRIVER=software SDL_VIDEODRIVER=x11 SDL_AUDIODRIVER=dummy ALSOFT_DRIVERS=null \
        hatari --confirm-quit off --tos $SHOP/programs/st-cad-kidron/setup/emutos/emutos-512k-1.4/etos512us.img \
        --machine st --memsize 4 --monitor mono --sound off --mousewarp off --statusbar off --drive-led off --window --zoom 1 \
        --borders off --frameskips 0 --fastfdc on --compatible off --cpu-exact off --cmd-fifo "$W/hatari.fifo" --avi-vcodec png --png-level 1 \
        --avirecord --avi-file "$W/takes/$2.avi" --harddrive "$W/c" --auto 'C:\FREEDEE.PRG' >hatari.log 2>&1 </dev/null &
    echo $! >hatari.pid
    for i in $(seq 200); do
        w=$(DISPLAY=:$N xdotool search --onlyvisible --class hatari 2>/dev/null | head -1)
        [ -n "$w" ] && break; sleep .2
    done
    DISPLAY=:$N xdotool windowmove $w 0 0 windowfocus $w
    echo "started $w";;
esac
