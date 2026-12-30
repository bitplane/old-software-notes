cd ~/work/versacad-mac; export WORK=$PWD DISPLAY=:388; bash stop.sh
hmount emu/boot.dsk >/dev/null
for f in VCADfonts Block DGreek Duplex English Gothic IDuplex ITriplex Math Round SGreek Sign Simplex Slant Stick Triplex; do hcopy -m ":VersaCAD:Utilities:$f" bin/x.bin && hcopy -m bin/x.bin ":VersaCAD:$f"; done
hls :VersaCAD; humount
