#!/usr/bin/env bash
set -euo pipefail
work=$(realpath "${MM_WORK:-$PWD}")
export DISPLAY=${MM_DISPLAY:-:1002}
[[ $DISPLAY =~ ^:100[0-9]$ ]] || { echo 'Choose a hidden display in :1000–:1009' >&2; exit 2; }
unset WAYLAND_DISPLAY WAYLAND_SOCKET
export DBUS_SESSION_BUS_ADDRESS=unix:path=/nonexistent
export __EGL_VENDOR_LIBRARY_FILENAMES=/usr/share/glvnd/egl_vendor.d/50_mesa.json LIBGL_ALWAYS_SOFTWARE=1
case "${1:-}" in
  display)
    [[ ! -e /tmp/.X${DISPLAY#:}-lock && ! -S /tmp/.X11-unix/X${DISPLAY#:} ]]
    exec Xvfb "$DISPLAY" -screen 0 1024x768x24 -nolisten tcp -extension GLX -extension MIT-SHM
    ;;
  wm)
    xdpyinfo >/dev/null
    exec openbox --sm-disable
    ;;
  wine|stop-wine)
    xdpyinfo >/dev/null
    [[ -f "$work/prefix/drive_c/MM/metalman.exe" && ! -L "$work/prefix/dosdevices/z:" ]]
    mkdir -p "$work/wine-tmp"
    printf 'root:x:0:0:root:/root:/bin/bash\ncad:x:%s:%s::/home/cad:/bin/bash\n' "$(id -u)" "$(id -g)" > "$work/wine-tmp/passwd"
    command=(/opt/wine-stable/bin/wine explorer /desktop=mm,1024x768 'C:\MM\metalman.exe')
    if [[ $1 = stop-wine ]]; then command=(/opt/wine-stable/bin/wineserver -k); fi
    exec bwrap --ro-bind /usr /usr --ro-bind /opt/wine-stable /opt/wine-stable \
      --ro-bind /etc /etc --ro-bind "$work/wine-tmp/passwd" /etc/passwd \
      --symlink usr/lib /lib --symlink usr/lib64 /lib64 --symlink usr/bin /bin \
      --ro-bind /dev/null /usr/lib/x86_64-linux-gnu/libcups.so.2 \
      --proc /proc --dev /dev --bind "$work/wine-tmp" /tmp \
      --bind "/tmp/.X11-unix/X${DISPLAY#:}" "/tmp/.X11-unix/X${DISPLAY#:}" \
      --tmpfs /home --dir /home/cad --bind "$work/prefix" /home/cad/prefix \
      --unshare-net --unshare-ipc --die-with-parent \
      --unsetenv XDG_RUNTIME_DIR --unsetenv SSH_AUTH_SOCK \
      --setenv HOME /home/cad --setenv USER cad --setenv LOGNAME cad \
      --setenv WINEPREFIX /home/cad/prefix --setenv WINEDEBUG "${MM_WINEDEBUG:--all}" \
      --setenv WINEDLLOVERRIDES 'winemenubuilder.exe=d;mscoree=d;mshtml=d' \
      --chdir /home/cad/prefix/drive_c/MM "${command[@]}"
    ;;
  *) echo "Usage: $0 {display|wm|wine|stop-wine}" >&2; exit 2 ;;
esac
