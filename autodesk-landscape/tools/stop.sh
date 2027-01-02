# stop DOSBox-X, openbox and Xvfb by their saved ids (run inside the box)
W=${W:?set W to the work folder}
list(){ echo $1; local c; for c in $(ps -o pid= --ppid $1); do list $c; done; }
A=$(list $(cat $W/dosbox.pid)); kill -CONT $A 2>/dev/null; kill $A 2>/dev/null; sleep 1
for f in ob xvfb; do kill $(cat $W/$f.pid) 2>/dev/null; done
