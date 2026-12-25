# env.sh - source on the build machine. Hidden display :481, own Wine prefix in a box with no network, no home folder, Japanese locale
D=$HOME/tmp/mtcad-learn; cd $D; . $D/tools/hidden-display.sh; export DISPLAY=:481
if [ "${WV:-new}" = 9 ]; then WD=$HOME/tmp/cad-vantage-learn/wine9/deb/opt/wine-stable; PF=pfx9; WA=win32; else WD=/opt/wine-stable; PF=pfx; WA=win64; fi
box() { nice bwrap --ro-bind /usr /usr --ro-bind $WD /opt/wine-stable --ro-bind /etc /etc \
 --symlink usr/lib /lib --symlink usr/lib64 /lib64 --symlink usr/bin /bin --symlink usr/sbin /sbin \
 --proc /proc --dev /dev --bind $D/box/tmp /tmp --bind /tmp/.X11-unix/X481 /tmp/.X11-unix/X481 \
 --tmpfs $HOME --bind $D/box /box --ro-bind $HOME/tmp/cad-vantage-learn/lib32 /lib32x --ro-bind $D/loc /loc --unshare-net --unshare-ipc --die-with-parent \
 --unsetenv WAYLAND_DISPLAY --unsetenv XDG_RUNTIME_DIR --unsetenv SSH_AUTH_SOCK --setenv USER user --setenv LOGNAME user --setenv LD_LIBRARY_PATH /lib32x \
 --setenv HOME /box --setenv DISPLAY :481 --setenv WINEARCH $WA --setenv WINEPREFIX /box/$PF --setenv WINEDEBUG "${WINEDEBUG:--all}" --setenv LOCPATH /loc --setenv LC_ALL ja_JP.UTF-8 --setenv LANG ja_JP.UTF-8 \
 --setenv WINEDLLOVERRIDES "winemenubuilder.exe=d;mscoree=d;mshtml=d" --chdir ${CWD:-/box} "$@"; }
