# Restart Fuse with a tape holding the program and all test drawings, load each, take a picture. Run in the box.
W=$HOME/work/zx-spectrum-cad; T=${OLDCAD:?set OLDCAD to the workshop folder}/programs/zx-spectrum-cad/new/testdata
kill $(cat $W/fuse.pid) 2>/dev/null; sleep 1
bash $W/scripts/d.sh k:F10 s:1 k:Return s:2
bash $W/scripts/start.sh $W/all.tzx >/dev/null
bash $W/scripts/d.sh k:j c:Control_L+p c:Control_L+p k:Return s:14 c:Shift_L+0 s:2
for f in $(ls $T/*.tzx | sort); do n=$(basename $f .tzx)
  bash $W/scripts/d.sh c:Shift_L+z s:2 k:l k:Return s:1 t:$n k:Return k:k k:Return s:6 p:r_$n
done
