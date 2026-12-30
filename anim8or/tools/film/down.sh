J=~/work/anim8or
for f in sandbox xvfb; do p=$(cat $J/$f.pid); [ -n "$p" ] && ps -o args= -p $p | grep -qE '348' && kill $p; done; sleep 1
