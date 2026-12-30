# snap.sh save|load NAME: keep or bring back the whole machine
cd ~/work/master-cad; mkdir -p snaps
if [ $1 = save ]; then rm -f snap.sav; echo "hatari-shortcut savemem" > hatari.fifo; for i in $(seq 100); do [ -s snap.sav ] && break; sleep .1; done; sleep 1.5; cp snap.sav snaps/$2.sav; ls -la snaps/$2.sav
else cp snaps/$2.sav snap.sav; echo "hatari-shortcut loadmem" > hatari.fifo; sleep 1.5; fi
