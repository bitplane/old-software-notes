cd ~/work/inquire-design
. ${SHOP:?set SHOP to the workshop folder}/shared/tools/hidden-display.sh
if ! kill -0 $(cat pids.xvfb 2>/dev/null) 2>/dev/null; then
 setsid Xvfb :460 -screen 0 1280x1024x24 +extension GLX -extension MIT-SHM >xvfb.log 2>&1 & echo $! >pids.xvfb
 hidden_ready 460 || exit 1
 DISPLAY=:460 setsid openbox >openbox.log 2>&1 & echo $! >pids.openbox
fi
export WINEPREFIX=~/work/inquire-design/wineprefix WINEDLLOVERRIDES="winemenubuilder.exe,winebrowser.exe=d;mscoree,mshtml=" WINEDEBUG=-all
setsid ${SHOP:?set SHOP to the workshop folder}/tools/sandbox --display 460 ~/work/inquire-design -- sh -c 'wine reg add "HKCU\Software\Wine\X11 Driver" /v UseEGL /d N /f; cd "wineprefix/drive_c/Program Files (x86)/Inquire Design 2.0/program/bin" && wine "Inquire Design 2.0.exe"; wineserver -w' >app.log 2>&1 &
echo $! >pid.app
