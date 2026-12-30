#!/usr/bin/env bash
# Run inside tools/box. Only this job's private Wine prefix and display are used.
set -euo pipefail
work=~/work/terramodel
workshop=$(cd "$(dirname "$(readlink -f "$0")")/../../../../.." && pwd)
display=1535
export DISPLAY=:$display
export WINEPREFIX="$work/wineprefix" WINEDEBUG=${TM_WINEDEBUG:--all}
mkdir -p "$work"
cd "$work"

wine_box() {
    "$workshop/tools/sandbox" --display "$display" "$work" -- "$@"
}

case ${1:-} in
    setup)
        if xdpyinfo >/dev/null 2>&1; then
            echo "Display $DISPLAY is occupied" >&2
            exit 1
        fi
        setsid Xvfb "$DISPLAY" -screen 0 1024x768x24 -nolisten tcp >xvfb.log 2>&1 &
        echo $! >xvfb.pid
        for attempt in {1..50}; do
            if xdpyinfo >/dev/null 2>&1; then break; fi
            sleep .1
        done
        xdpyinfo >/dev/null
        setsid openbox >openbox.log 2>&1 &
        echo $! >openbox.pid
        innoextract -s -d unpack "$workshop/programs/terramodel/original/Installer_for_Terramodel_10.61_with_Sentinel_from_Geocomp_Systems.exe" >innoextract.log
        wine_box bash -c 'wineboot -i && wineserver -w' >wineboot.log 2>&1
        mkdir -p helpers
        sed 's/oc-try-terramodel/oc-film-terramodel/g' "$workshop/programs/terramodel/new/notes/tools/setup.sh" >helpers/setup.sh
        ln -s unpack x
        bash helpers/setup.sh
        # InstallShield normally installs these two 32-bit MFC runtimes.
        cp un/_New_MFC_6_Runtime_*/*MFC42*.DLL "$WINEPREFIX/drive_c/windows/syswow64/"
        wine_box bash -c 'cd "$WINEPREFIX/drive_c/tm2"; for dll in program/*.dll shared/*.dll; do wine regsvr32 /s "$dll"; done; wineserver -w' >register.log 2>&1
        ;;
    start)
        test -f "$WINEPREFIX/drive_c/tm2/program/Terramodel.exe"
        xdpyinfo >/dev/null
        if test -f wine.pid && kill -0 "$(cat wine.pid)" 2>/dev/null; then
            echo 'This job already has a Wine session' >&2
            exit 1
        fi
        setsid "$workshop/tools/sandbox" --display "$display" "$work" -- bash -c 'cd "$WINEPREFIX/drive_c/tm2/program" && wine explorer /desktop=Terramodel,1024x768 "C:\tm2\Terramodel\Terramodel.exe"; wineserver -w' >terramodel.log 2>&1 &
        echo $! >wine.pid
        ;;
    stop)
        for name in wine openbox xvfb; do
            if test -f "$name.pid"; then
                pid=$(cat "$name.pid")
                if kill -0 "$pid" 2>/dev/null; then kill "$pid"; fi
                rm -- "$name.pid"
            fi
        done
        ;;
    *) echo 'Usage: runtime.sh setup|start|stop' >&2; exit 2;;
esac
