#!/usr/bin/env bash
# Run a group with the named editor view active in the private guest.
set -euo pipefail
[[ ${DISPLAY:-} =~ ^:176[0-9]$ ]]
ui=${UI:?Set UI to the plan/tools/ui helper}
mkdir -p export-stills

file_menu() {
    local row=$1
    shift
    local keys=(alt+f)
    for ((i=0; i<row; i++)); do
        keys+=(Down)
    done
    "$ui" key "${keys[@]}" "$@"
    sleep .5
}

export_menu() {
    local row=$1
    local keys=(Right)
    for ((i=0; i<row; i++)); do
        keys+=(Down)
    done
    file_menu 7 "${keys[@]}" Return
}

filename() {
    "$ui" type "C:\\FILM\\$1"
    "$ui" key Return
    sleep .7
}

metafile() {
    local name=$1
    shift
    export_menu 2
    "$ui" drag "$@"
    sleep .4
    filename "$name"
    "$ui" shot "export-stills/$name-width.png"
    "$ui" key Return
    sleep .7
}

case ${1:-} in
    plan)
        export_menu 0
        filename SUMMER.DXF
        export_menu 1
        filename ALL.DXF
        metafile KITCH2D.WMF 2 64 622 454
        file_menu 8 Return
        "$ui" shot export-stills/print-before.png
        "$ui" click 70 165
        "$ui" click 47 207
        "$ui" click 293 122
        sleep 2
        "$ui" shot export-stills/print-after.png
        ;;
    overview)
        metafile KITCH3D.WMF 106 86 494 454
        ;;
    materials)
        "$ui" key alt+o Down Down Down Right Return
        sleep 1
        "$ui" shot export-stills/materials.png
        export_menu 3
        "$ui" shot export-stills/materials-export.png
        filename SUMMER.TXT
        file_menu 4 Return
        sleep .75
        test -s retail-guest/FILM/SUMMER.MT1
        "$ui" shot export-stills/materials-saved.png
        ;;
    *) echo "Usage: export.sh plan|overview|materials" >&2; exit 2 ;;
esac
