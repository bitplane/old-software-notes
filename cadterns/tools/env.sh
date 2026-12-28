# env.sh - sourced by the other scripts here.
#   WORK=your work folder (default ~/work/cadterns)  DISP=display number (default 2540)
: "${WORK:=$HOME/tmp/oc-try-cadterns}" "${DISP:=2540}"
. ~/oldcad-data/shared/tools/hidden-display.sh
export DISPLAY=:$DISP
BOX="$WORK/box"              # everything Windows sees: $BOX/pfx/drive_c is C:
