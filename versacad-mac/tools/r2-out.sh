# out.sh : stop the emulator, copy the k_* drawings out of the disk into r2/out
J=$HOME/work/versacad-mac; . $J/r2/lib.sh; resume; bash $J/scripts/stop.sh; sleep 2
mkdir -p $J/r2/out; cd $J/r2/out; hmount $J/emu/boot.dsk >/dev/null
hls -1 ":"; hls -R ":" 2>/dev/null | grep -i -m5 hypercard; hls -l ":VersaCAD:" | grep -E "k_|plot1"
for f in $(hls -1 ":VersaCAD:" | grep -E "^(k_|plot1|from)"); do hcopy -r ":VersaCAD:$f" $f.vcad; hcopy -m ":VersaCAD:$f" $f.vcad.macbin; done

humount
