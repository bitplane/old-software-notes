# Source from the workspace.
pick() {
    tools/ui mousemove "$1" 25 sleep .20 mousedown 3 sleep .17 mousemove "$1" "$2" sleep .18
    if [[ $# == 4 ]]; then tools/ui mousemove "$3" "$4" sleep .18; fi
    tools/ui mouseup 3 sleep .35
}
file_name() {
    tools/ui input 560,176,1 End
    tools/ui input $(printf "BackSpace %.0s" {1..16})
    tools/ui input "@$1" 322,234,1
    sleep .7
}
save_as() { pick 94 78 220 "$1"; sleep .55; file_name "$2"; }
save_drawing() { save_as 78 "$1"; }
open_drawing() { pick 90 51 220 51; sleep .6; }
point() { tools/ui input "$1,$2,1"; }
drawer_name() {
    tools/ui input 635,89,1 End
    tools/ui input $(printf 'BackSpace %.0s' {1..20}) "@$1" Return
    sleep .75
}
new_name() { tools/ui input 500,177,1 "@$1" 322,234,1; }
reopen() {
    open_drawing
    tools/ui input 92,120,1
    sleep 1.2
    new_name "$1"
    sleep 1
}
