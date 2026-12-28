#!/bin/sh
# box.sh CMD... - run CMD boxed in, with our own copy of 32-bit Wine 9.0 (which runs 16-bit programs):
# no network, no home folder but $WORK/box (seen as /home/user/box), no real printers.
. "$(dirname "$(readlink -f "$0")")/env.sh"
hidden_ready "$DISP" || exit 1
mkdir -p "$BOX/tmp"
exec bwrap --ro-bind /usr /usr --ro-bind "$WORK/wine9" /opt/wine-stable --ro-bind /etc /etc \
 --ro-bind "$WORK/passwd" /etc/passwd --symlink usr/lib /lib --symlink usr/lib64 /lib64 --symlink usr/bin /bin \
 --symlink usr/sbin /sbin --proc /proc --dev /dev --bind "$BOX/tmp" /tmp \
 --bind "/tmp/.X11-unix/X$DISP" "/tmp/.X11-unix/X$DISP" --tmpfs /home --dir /home/user --bind "$BOX" /home/user/box \
 --ro-bind "$WORK/lib32" /lib32x --unshare-net --unshare-ipc --die-with-parent \
 --unsetenv WAYLAND_DISPLAY --unsetenv XDG_RUNTIME_DIR --unsetenv SSH_AUTH_SOCK --unsetenv DBUS_SESSION_BUS_ADDRESS \
 --setenv LD_LIBRARY_PATH /lib32x --setenv WINEARCH win32 --setenv HOME /home/user/box --setenv USER user \
 --setenv LOGNAME user --setenv DISPLAY ":$DISP" --setenv WINEPREFIX /home/user/box/pfx \
 --setenv CUPS_SERVER /home/user/box/cups/sock --setenv WINEDEBUG "${WINEDEBUG:-err+all,fixme-all}" \
 --setenv WINEDLLOVERRIDES "winemenubuilder.exe=d;mscoree=d;mshtml=d" --chdir /home/user/box "$@"
