# env.sh - source on EMU_HOST. Hidden display :241, own Wine 9 (32-bit) and prefix in a box with no network and no home folder.
D=$HOME/tmp/cad-vantage-learn; cd $D; . $D/tools/hidden-display.sh; export DISPLAY=:241; W=/opt/wine-stable/bin; P=pfx9
box() { nice bwrap --ro-bind /usr /usr --ro-bind $D/wine9/deb/opt/wine-stable /opt/wine-stable --ro-bind /etc /etc \
 --tmpfs /usr/share/fonts --ro-bind /usr/share/fonts/truetype/msttcorefonts /usr/share/fonts/truetype/msttcorefonts --symlink usr/lib /lib --symlink usr/lib64 /lib64 --symlink usr/bin /bin --symlink usr/sbin /sbin \
 --proc /proc --dev /dev --bind $D/box/tmp /tmp --bind /tmp/.X11-unix/X241 /tmp/.X11-unix/X241 \
 --tmpfs $HOME --bind $D/box /box --ro-bind $D/lib32 /lib32x --unshare-net --unshare-ipc --die-with-parent \
 --unsetenv WAYLAND_DISPLAY --unsetenv XDG_RUNTIME_DIR --unsetenv SSH_AUTH_SOCK --setenv USER user --setenv LOGNAME user --setenv LD_LIBRARY_PATH /lib32x \
 --setenv HOME /box --setenv DISPLAY :241 --setenv WINEARCH win32 --setenv WINEPREFIX /box/pfx9 --setenv WINEDEBUG "${WINEDEBUG:--all}" --setenv LC_ALL en_US.UTF-8 \
 --setenv WINEDLLOVERRIDES "winemenubuilder.exe=d;mscoree=d;mshtml=d" --chdir ${CWD:-/box} "$@"; }
