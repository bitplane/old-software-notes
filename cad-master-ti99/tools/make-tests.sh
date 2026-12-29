# make-tests.sh N... : run sessions sN.txt, each a fresh start of the emulator; keep the disk after each.
W=$HOME/work/cad-master-ti99; E=$W/emu
for n in "$@"; do bash $W/scripts/start.sh >/dev/null; bash $W/scripts/do.sh $W/scripts/s$n.txt; sleep 1; cp $E/disk1.dsk $E/after$n.dsk; done
