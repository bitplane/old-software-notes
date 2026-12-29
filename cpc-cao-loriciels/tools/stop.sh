cd $HOME/work/cpc-cao-loriciels
for f in cap32.pid openbox.pid xvfb.pid; do p=$(cat $f 2>/dev/null); [ -n "$p" ] && kill $p 2>/dev/null; done; sleep 2
for f in cap32.pid openbox.pid xvfb.pid; do p=$(cat $f); kill -0 $p 2>/dev/null && echo "$f $p alive"; done; echo stopped
