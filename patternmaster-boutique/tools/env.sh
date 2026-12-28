# source me: . env.sh   (PM_WORK = work folder, PM_DISPLAY = display number)
PM_WORK=${PM_WORK:-$HOME/tmp/oc-try-patternmaster-boutique}
PM_DISPLAY=${PM_DISPLAY:-2560}
. ~/oldcad-data/shared/tools/hidden-display.sh
export DISPLAY=:$PM_DISPLAY
export WINEPREFIX=$PM_WORK/wine
export WINEDEBUG=-all
export WINEDLLOVERRIDES="winemenubuilder.exe=d;winebrowser.exe=d;mscoree,mshtml="
export USER=user LOGNAME=user WINEUSERNAME=user   # or our account name ends up in the prefix
# every wine command must go through this: no network, host name "pc", and no view of
# the home or data folders apart from the work folder
nwine() {
    local d="$PM_WORK/wine/drive_c"; [ -d "$d/BoutiqueDemo" ] && d="$d/BoutiqueDemo"
    bwrap --unshare-user --unshare-net --unshare-uts --hostname pc --dev-bind / / \
          --tmpfs /home --tmpfs /data --tmpfs /run/cups --bind "$PM_WORK" "$PM_WORK" --chdir "$d" -- wine "$@"
}
