# env.sh - source this before anything that starts wine for Wild Things!.
#   WORK = your work folder (default ~/work/wild-things)
#   DISP = hidden display number (default 2570)
#   TOOLS = this folder (worked out from the calling script)
: "${WORK:=$HOME/tmp/oc-try-wild-things}" "${DISP:=2570}"
TOOLS=$(dirname "$(readlink -f "$0")")
. "$TOOLS/../../../../../shared/tools/hidden-display.sh"
export DISPLAY=:$DISP WINEPREFIX="$WORK/work/wp" WINEDEBUG="${WINEDEBUG:--all}" WINEDLLOVERRIDES="mscoree,mshtml=;winemenubuilder.exe,winebrowser.exe=d"   # winebrowser would start the REAL browser of this computer
export USER=user LOGNAME=user USERNAME=user
export CUPS_SERVER="$WORK/work/cups/sock"    # the private print server of cups.sh, never the real one
export BROWSER=/bin/false
ISOLATE="unshare --map-user=4242 --map-group=4242 -n"   # no network; a made-up user id, so our account is not the Windows user
