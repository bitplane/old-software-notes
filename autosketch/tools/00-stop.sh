W=~/work/autosketch-data
for f in app.pid openbox.pid xvfb.pid; do [ -f $W/$f ] && { p=$(cat $W/$f); kill -CONT $p 2>/dev/null; kill $p 2>/dev/null; }; done
sleep 2
