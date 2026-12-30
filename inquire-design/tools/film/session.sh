#!/bin/bash
# session.sh start|app|stop : hidden display :336 (888x500), window manager, Inquire Design. In the box.
cd ~/work/inquire-design
. $OLDCAD/shared/tools/hidden-display.sh
export WINEPREFIX=$PWD/wineprefix WINEDEBUG=-all WINEDLLOVERRIDES="winemenubuilder.exe,winebrowser.exe=d;mscoree,mshtml="
case $1 in
start) mkdir -p fb; setsid Xvfb :336 -screen 0 888x500x24 +extension GLX -extension MIT-SHM +bs -nocursor -fbdir $PWD/fb >xvfb.log 2>&1 & echo $! >pid.xvfb
  hidden_ready 336 || exit 1
  setsid python3 tools/redirect.py >redirect.log 2>&1 & echo $! >pid.redirect
  cat >openbox.xml <<X
<openbox_config xmlns="http://openbox.org/3.4/rc"><theme><name>Clearlooks</name></theme>
<applications><application name="*" type="normal"><focus>yes</focus></application><application title="*Inquire Design" type="normal"><maximized>yes</maximized></application></applications></openbox_config>
X
  DISPLAY=:336 setsid openbox --config-file $PWD/openbox.xml >openbox.log 2>&1 & echo $! >pid.openbox;;
app) setsid $OLDCAD/tools/sandbox --display 336 ~/work/inquire-design -- sh -c \
  'cd "wineprefix/drive_c/Program Files (x86)/Inquire Design 2.0/program/bin" && wine "Inquire Design 2.0.exe"; wineserver -w' >app.log 2>&1 & echo $! >pid.app;;
stop) for p in app openbox redirect xvfb; do [ -f pid.$p ] && kill $(cat pid.$p); done;;
esac
