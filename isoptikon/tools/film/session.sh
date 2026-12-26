#!/bin/bash
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")/.."
BASE=$PWD
export DISPLAY=:${ISO_DISPLAY:-751}
. "${ISO_REPO:-$PWD/../oldcad-data}/shared/tools/hidden-display.sh"
case "${1:-}" in
display)
    [[ ! -e /tmp/.X${DISPLAY#:}-lock && ! -S /tmp/.X11-unix/X${DISPLAY#:} ]]
    exec nice -n 10 Xvfb "$DISPLAY" -screen 0 1450x1000x24 -nolisten tcp -extension GLX
    ;;
wm)
    hidden_ready "${DISPLAY#:}"
    exec nice -n 10 openbox --sm-disable
    ;;
wine)
    hidden_ready "${DISPLAY#:}"
    BOX="$BASE/${ISO_BOX:-boxes/free}"
    GUEST_FOLDER=$(awk -F: '$1 == "user" { print $6 }' "$BASE/tools/passwd")
    [[ $GUEST_FOLDER = /home/* ]]
    echo "$$" > "${ISO_RUN:-work}/wine.pid"
    [[ ! -e $BOX/pfx/dosdevices/z: && ! -L $BOX/pfx/dosdevices/z: ]]
    args=(/opt/wine-stable/bin/wine explorer /desktop=cad,1024x768 Isoptikon.exe)
    if [[ -n ${ISO_OPEN:-} ]]; then args+=("$ISO_OPEN"); fi
    exec nice -n 10 /usr/bin/bwrap \
      --ro-bind /usr /usr --ro-bind /opt/wine-stable /opt/wine-stable \
      --ro-bind /etc /etc --ro-bind "$BASE/tools/passwd" /etc/passwd \
      --symlink usr/lib /lib --symlink usr/lib64 /lib64 --symlink usr/bin /bin \
      --ro-bind /dev/null /usr/lib/x86_64-linux-gnu/libcups.so.2 \
      --proc /proc --dev /dev --bind "$BOX/tmp" /tmp \
      --bind "/tmp/.X11-unix/X${DISPLAY#:}" "/tmp/.X11-unix/X${DISPLAY#:}" \
      --tmpfs /home --bind "$BOX" "$GUEST_FOLDER" --unshare-net --unshare-ipc \
      --unshare-pid --die-with-parent --unsetenv XDG_RUNTIME_DIR --unsetenv SSH_AUTH_SOCK \
      --setenv HOME "$GUEST_FOLDER" --setenv USER user --setenv LOGNAME user \
      --setenv WINEPREFIX "$GUEST_FOLDER/pfx" --setenv WINEDEBUG -all \
      --setenv WINEDLLOVERRIDES 'winemenubuilder.exe=d;mscoree=d;mshtml=d' \
      --chdir "$GUEST_FOLDER/pfx/drive_c/ISOP" \
      "${args[@]}"
    ;;
*) exit 2 ;;
esac
