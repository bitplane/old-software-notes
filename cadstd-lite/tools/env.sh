# env.sh - source on EMU_HOST: hidden display :231, own Wine prefix, no network. Never opens on the real desktop.
D=$HOME/tmp/cadstd-lite-learn; cd $D; . $D/hidden-display.sh; export DISPLAY=:231 WINEPREFIX=$D/prefix WINEDEBUG=-all WINEDLLOVERRIDES="winemenubuilder.exe,mscoree,mshtml=" LC_ALL=en_US.UTF-8
export USER=user LOGNAME=user; SCR=1024x768
W() { nice unshare -rn /usr/local/bin/wine "$@"; }
