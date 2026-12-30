W=${FILM_WORK:?set it to the work folder}
[ -s $W/run/hatari.pid ] || exit 0; kill -INT -- -$(cat $W/run/hatari.pid) 2>/dev/null; sleep 2
kill -- -$(cat $W/run/hatari.pid) 2>/dev/null
[ "$1" = all ] && kill $(cat $W/run/xvfb.pid) 2>/dev/null
true
