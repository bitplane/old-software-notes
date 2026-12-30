#!/usr/bin/env bash
# Run inside the same box after the recorded take has saved YOKE.ZNG.
set -euo pipefail
work=$(realpath "$1")
operation=$2
tools=$(cd "$(dirname "$0")" && pwd)
cd "$work"
input() {
    bash "$tools/shoot.sh" input "$work" "$@"
}
command_line() {
    input "t:$1" k:Return
}
select_file() {
    input k:Escape "t:$1" k:Return w:3
}
close_io() {
    input k:Return w:1 k:Return
}
plot() {
    local name=$1 header=$2 footer=$3 path attempt
    path="st/zpcad/zpcad.zpl/$name.ZPL"
    input 616,136 150,288 468,216 w:2
    select_file "$name"
    for ((attempt=0; attempt<120; attempt++)); do
        if [[ -s "$path" ]] && tail -c 160 "$path" | rg -aq -- "$footer"; then
            if ! head -c 160 "$path" | rg -aq -- "$header"; then
                echo "$name was written in the wrong plot format" >&2
                return 1
            fi
            input w:2 s:"plot-$name"
            close_io
            return 0
        fi
        sleep 2
    done
    input s:"plot-error-$name"
    echo "$name did not finish writing" >&2
    return 1
}
format() {
    input 616,136 150,304 468,120 w:2
    select_file "$1"
    input s:"format-$1" k:Return
}
profile_plot() {
    local profile=$1 name=$2 header=$3 footer=$4
    local path="st/zpcad/zpcad.zpl/$name.ZPL"
    if [[ -s "$path" ]] && head -c 160 "$path" | rg -aq -- "$header" &&
        tail -c 160 "$path" | rg -aq -- "$footer"; then
        return 0
    fi
    format "$profile"
    if [[ "$profile" == HPGL_FA3 ]]; then
        command_line 'PL_MATCH=0'
        command_line 'PL_SCALE=1'
    fi
    plot "$name" "$header" "$footer"
}
plot_formats() {
    profile_plot TEX YOKETEX '^CS-Graphics V 1' '% ---eof---'
    profile_plot C_SOURCE YOKEC '^void plot_all' '^}\r?$'
    profile_plot HPGL_FA3 YOKEHP 'IN;PS3;' 'PU;SP0;'
}
case "$operation" in
    reopen)
        bash "$tools/shoot.sh" restart "$work"
        sleep 10
        input 616,136 150,112 468,120 w:2
        select_file YOKE
        input w:3 m555,352 s:reopened-yoke
        ;;
    text)
        input 616,136 150,160 468,120 w:2
        select_file KLARTEXT
        input k:Return
        command_line 'CR_SET=2'
        command_line 'KL_WRITE("YOKE.TXT")'
        input w:40 s:text-export
        ;;
    plots)
        mkdir -p st/zpcad/zpcad.zpl
        command_line 'ALLDESELECT()'
        command_line 'POINT(-625,-358)'
        command_line 'POINT(625,405)'
        input 58,331 517,51 584,168 616,216 w:2 s:plot-window
        input k:Return
        command_line 'PL_MATCH=-1'
        plot_formats
        ;;
    formats)
        close_io
        command_line 'PL_MATCH=-1'
        plot_formats
        ;;
    *) exit 2 ;;
esac
