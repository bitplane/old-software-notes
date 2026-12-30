#!/usr/bin/env bash
# Start the private display box and run Wine in the workshop sandbox, as siblings.
set -euo pipefail
work=$(realpath "~/work/a9cad")
scripts=$(cd "$(dirname "$0")" && pwd)
shop=$(cd "$scripts/../../../../.." && pwd)
export WINEPREFIX=$work/wineprefix WINEDEBUG=-all
mkdir -p "$work/box/commands" "$work/box/display"
chmod 1777 "$work/box/display"
start_x() {
    exec bwrap --unshare-user --unshare-pid --unshare-ipc --unshare-uts --unshare-net --hostname pc \
        --die-with-parent --new-session --clearenv \
        --ro-bind /usr /usr --symlink usr/bin /bin --symlink usr/sbin /sbin \
        --symlink usr/lib /lib --symlink usr/lib64 /lib64 \
        --ro-bind /etc /etc --ro-bind-try /var/cache/fontconfig /var/cache/fontconfig \
        --ro-bind "$shop" "$shop" --proc /proc --dev /dev --tmpfs /tmp --tmpfs /run \
        --dir /home/user --dir /home/user/tmp --bind "$work/box" ~/work/a9cad \
        --bind "$work/box/display" /tmp/.X11-unix \
        --setenv HOME /home/user --setenv LANG C.UTF-8 --setenv PATH /usr/local/bin:/usr/bin:/bin \
        --setenv A9CAD_SCRIPTS "$scripts" --chdir ~/work/a9cad \
        "$shop/tools/box" bash -euc '
        bash "$A9CAD_SCRIPTS/session.sh" display
        export DISPLAY=:1540
        for ((i=1;;i++)); do
            printf -v request "commands/%03d.sh" "$i"
            until test -f "$request"; do sleep .3; done
            if bash -e "$request" >"${request%.sh}.log" 2>&1; then
                echo 0 >"${request%.sh}.status"
            else
                echo $? >"${request%.sh}.status"
            fi
            if test -f commands/stop; then exit 0; fi
        done
        '
}
run_wine() {
    "$shop/tools/sandbox" --display 1540 "$work" -- "$shop/tools/box" sh -ec "$1"
}
case "${1:-}" in
    display) start_x ;;
    attach)
        test -S "$work/box/display/X1540"
        if [ ! -S /tmp/.X11-unix/X1540 ]; then
            ln -s "$work/box/display/X1540" /tmp/.X11-unix/X1540
        fi
        [ "$(readlink /tmp/.X11-unix/X1540)" = "$work/box/display/X1540" ]
        ;;
    setup)
        "$0" attach
        run_wine 'wineboot -i; wine winecfg -v winxp; wine reg add "HKCU\Software\Wine\X11 Driver" /v GrabPointer /d N /f; wineserver -w'
        rm -f -- "$WINEPREFIX/dosdevices/z:"
        mkdir -p "$WINEPREFIX/drive_c/inst" "$WINEPREFIX/drive_c/drawings"
        cp "$shop/programs/a9cad/original/A9CADV2Setup.exe" "$WINEPREFIX/drive_c/inst/"
        run_wine 'wine explorer /desktop=a9,1152x648 "C:\inst\A9CADV2Setup.exe"; wineserver -w'
        ;;
    start)
        "$0" attach
        run_wine 'wine explorer /desktop=a9,1152x648 "C:\Program Files (x86)\A9Tech\A9CAD\a9cad.exe"; wineserver -w'
        ;;
    detach)
        if [ "$(readlink /tmp/.X11-unix/X1540)" = "$work/box/display/X1540" ]; then
            rm -- /tmp/.X11-unix/X1540
        fi
        ;;
    *) echo "Usage: $0 display|setup|start|attach|detach" >&2; exit 2 ;;
esac
