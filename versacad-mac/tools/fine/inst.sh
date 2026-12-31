# inst.sh N DISPLAY : second machine in iN/ : clean disk with the program and our drawings (from fin/) in one folder. In the box.
set -e
W=~/work/versacad-mac; I=$W/i$1; D=$2; mkdir -p $I/dl $I/emu $I/shots $I/ref; cd $I
cp -n $W/dl/BasiliskII-x86_64.AppImage $W/dl/Quadra-650.rom dl/; [ -d emu/b2 ] || cp -r $W/emu/b2 emu/b2; cp $W/ref/* ref/
cp $W/dl/System753.dsk emu/boot.dsk
export HOME_=$HOME; export HOME=$I
hmount emu/boot.dsk >/dev/null; hmkdir :VersaCAD; cd "$W/bin/VersaCAD 2.1 f"
for f in "VersacadII 2.1 Deutsch" VCADhatch "Versacad3D Deutsch" "VersaCAD3D Prefs"; do hcopy -m "$f.bin" ":VersaCAD:$f"; done
for f in Utilities/*.bin; do hcopy -m "$f" ":VersaCAD:$(basename "$f" .bin)"; done
hcopy -m Utilities/VCADpatterns.bin :VersaCAD:VCADstyles
[ -e "VersaLINK.bin" ] && hcopy -m VersaLINK.bin :VersaCAD:VersaLINK
for f in $W/fin2/*; do hcopy -m "$f" ":VersaCAD:$(basename "$f")"; done
[ -e $W/prefs.bin ] && hcopy -m $W/prefs.bin ":VersaCAD:VersaCAD Prefs"
hls :VersaCAD | tail -5; humount; cd $I
sed "s#$W#$I#g" $W/emu/prefs > emu/prefs; sed "s/:412/:$D/g; s/X412/X$D/g; s/display 412/display $D/" $W/scripts/start.sh > start.sh
sed "s/:412/:$D/g; s/X412/X$D/g; s/display 412/display $D/; s/Xvfb.:412/Xvfb.:$D/" $W/scripts/stop.sh > stop.sh
cat > st.sh <<E
export WORK=$I WORKSHOP=${WORKSHOP:?} PYTHONPATH=$W/scripts PYTHONDONTWRITEBYTECODE=1 DISPLAY=:$D
cd \$WORK; timeout \${T:-7000} "\$@"
E
export HOME=$HOME_
bash st.sh bash start.sh 45; DISPLAY=:$D xset s off
