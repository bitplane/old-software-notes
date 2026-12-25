# env.sh - source on the emulator machine. Hidden display :461, own Wine 9 (32-bit) and prefix in a box with no network and no home folder.
D=$HOME/tmp/megacad-learn; cd $D; . $D/tools/hidden-display.sh; export DISPLAY=:461; W=/opt/wine-stable/bin
box() { nice bwrap --ro-bind /usr /usr --ro-bind $D/wine9/deb/opt/wine-stable /opt/wine-stable --ro-bind /etc /etc \
 --symlink usr/lib /lib --symlink usr/lib64 /lib64 --symlink usr/bin /bin --symlink usr/sbin /sbin \
 --proc /proc --dev /dev --bind $D/box/tmp /tmp --bind /tmp/.X11-unix/X461 /tmp/.X11-unix/X461 \
 --tmpfs $HOME --bind $D/box /box --ro-bind $D/lib32 /lib32x --unshare-net --unshare-ipc --unshare-pid --die-with-parent \
 --unsetenv WAYLAND_DISPLAY --unsetenv XDG_RUNTIME_DIR --unsetenv SSH_AUTH_SOCK --setenv USER user --setenv LOGNAME user --setenv LD_LIBRARY_PATH /lib32x \
 --setenv HOME /box --setenv DISPLAY :461 --setenv WINEARCH win32 --setenv WINEPREFIX /box/pfx2 --setenv WINEDEBUG "${WINEDEBUG:--all}" --setenv LOCPATH /box/loc --setenv LC_ALL pl_PL.UTF-8 --setenv LANG pl_PL.UTF-8 \
 --setenv WINEDLLOVERRIDES "winemenubuilder.exe=d;mscoree=d;mshtml=d" --chdir ${CWD:-/box} "$@"; }
