#!/usr/bin/env bash
# Run inside the private DOSBox-X installation used to reopen the filmed drawing.
set -euo pipefail
repo=${VC_REPO:-oldcad-data}
notes=$repo/programs/versacad/new/notes/tools
plan=$repo/programs/versacad/new/film/plan
work=$(realpath "${1:?work directory}")
display=${2:?hidden display number}
mode=${3:-formats}
export VCW=$work
draw=$work/c/VCAD53/V2D/DRAW
spool=$work/c/VCAD53/SPOOL
v() { "$notes/vk.py" -d "$display" "$@"; }
replay() { "$plan/rehearse.sh" "$work" "$display" "$@"; }
shot() { "$notes/shot.sh" "$1" "$display"; }

case "$mode" in
    formats)
        # Start in Drafting with FACE loaded. Go to DOS for the translators.
        replay spool leave export
        v line 'dlink /v face.dxf faced.2d' sleep 1 \
            line 'ilink /d face.igs facei.2d' sleep 1 \
            line 'vlink face.twg facet.2d /d' sleep 1 \
            line 'cd \' line vcad53 sleep 1
        replay start
        for suffix in D I T; do
            test -s "$draw/FACE$suffix.2D"
            v type fny sleep .4 type g sleep .4 type "FACE$suffix" key ctrl+End Return sleep .7 type q
            # These imports choose a tighter base view. Fit the entire drawing for the evidence picture.
            if [[ $suffix != T ]]; then
                v type ub sleep .3 line -2 line 16 line -1.5 sleep .3 type qk
            fi
            shot "opened-FACE$suffix"
        done
        ;;
    extras)
        # Start at C:\> in a separate copy of the take's drive.
        v line 'cd \vcad53' line enviro sleep 1 type 3s key Return Return
        v key space Return Return Return Return Return Return Return Return Return Return Return Return
        v type 2oaaa
        v key Return Return Return Return Return Return Return Return Return Return Return Return \
            Return Return Return Return Return Return type x sleep .6
        v line 'cd \' line vcad53 sleep 1
        replay start reopen
        v type fsl sleep .6 type FACE key ctrl+End Return sleep .6
        test -s "$draw/FACE.LST"
        shot display-list
        v type qqoc sleep .6 key Return sleep .4 type FACEPS key ctrl+End Return sleep .4 \
            key Return sleep .4 type l sleep .4 key Return sleep .5 type q
        test -s "$spool/FACEPS.SPL"
        ;;
    *)
        echo "usage: $0 WORK DISPLAY [formats|extras]" >&2
        exit 2
        ;;
esac
