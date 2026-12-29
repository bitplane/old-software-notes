# run a wine command in the sandbox: wine.sh ARGS...  (stays until it ends)
. "$(dirname "$0")/env.sh"
export WINEPREFIX=$W/wine WINEDLLOVERRIDES="winemenubuilder.exe=d;winebrowser.exe=d;mscoree,mshtml=" LANG=fr_FR.UTF-8
exec $T/sandbox --display $D "$W" -- "$@"
