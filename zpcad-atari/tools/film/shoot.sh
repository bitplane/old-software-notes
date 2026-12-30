#!/usr/bin/env bash
# Run inside tools/box with the job's job-local runtime directory as argument.
set -euo pipefail
action=$1
ZPCAD_WORK=$(realpath "$2")
ZPCAD_DISPLAY=1550
export ZPCAD_WORK ZPCAD_DISPLAY
export DISPLAY=:$ZPCAD_DISPLAY
cd "$ZPCAD_WORK"
shop=~/oldcad-data
film=$shop/programs/zpcad-atari/new/film
case "$action" in
    prepare)
        mkdir -p st unpack shots
        if [[ ! -f st/zpcad/zpcad.prg && ! -f st/zpcad/ZPCAD.PRG && ! -f st/ZPCAD/ZPCAD.PRG ]]; then
            cp "$shop/programs/zpcad-atari/original/PDATS398.msa" unpack/disk.msa
            (cd unpack && hmsa disk.msa >/dev/null && MTOOLS_SKIP_CHECK=1 mcopy -n -i disk.st ::CAD.TOS .)
            (cd st && lha xq ../unpack/CAD.TOS)
        fi
        ;;
    display)
        if [[ -e xvfb.pid ]] && kill -0 "$(cat xvfb.pid)" 2>/dev/null && xdpyinfo >/dev/null 2>&1; then
            exit 0
        fi
        if xdpyinfo >/dev/null 2>&1; then
            echo "Display $DISPLAY is already in use" >&2
            exit 1
        fi
        setsid Xvfb "$DISPLAY" -screen 0 840x600x24 -nolisten tcp -extension GLX >xvfb.log 2>&1 &
        echo "$!" >xvfb.pid
        ;;
    start)
        if [[ -e sandbox.pid ]] && kill -0 "$(cat sandbox.pid)" 2>/dev/null; then
            echo "Hatari sandbox is already running" >&2
            exit 1
        fi
        rom=$shop/programs/st-cad-kidron/setup/emutos/emutos-512k-1.4/etos512us.img
        setsid "$shop/tools/sandbox" --display "$ZPCAD_DISPLAY" "$ZPCAD_WORK" -- "${ZPCAD_HATARI:-hatari}" \
            --confirm-quit off --tos "$rom" --machine st --memsize 4 --monitor mono \
            --sound off --mousewarp off --statusbar off --drive-led off --window --zoom 1 \
            --borders off --frameskips 0 --fastfdc on --harddrive "$ZPCAD_WORK/st" \
            --auto 'C:\\ZPCAD\\ZPCAD.PRG' >hatari.log 2>&1 &
        echo "$!" >sandbox.pid
        window=
        for ((attempt=0; attempt<50; attempt++)); do
            window=$(xdotool search --onlyvisible --class hatari | head -1) || true
            [[ -z "$window" ]] || break
            sleep .2
        done
        if [[ -z "$window" ]]; then
            cat hatari.log >&2
            exit 1
        fi
        xdotool windowmove "$window" 100 100 windowfocus "$window" mousemove 420 300
        echo '320 200' >position-1550
        ;;
    input)
        shift 2
        python3 "$film/tools/go.py" "$@"
        ;;
    stop)
        for pidfile in sandbox.pid xvfb.pid; do
            [[ -e "$pidfile" ]] || continue
            kill "$(cat "$pidfile")" 2>/dev/null || true
        done
        rm -f -- sandbox.pid xvfb.pid
        ;;
    restart)
        kill "$(cat sandbox.pid)"
        rm -- sandbox.pid
        sleep 1
        exec bash "$0" start "$ZPCAD_WORK"
        ;;
    *) exit 2 ;;
esac
