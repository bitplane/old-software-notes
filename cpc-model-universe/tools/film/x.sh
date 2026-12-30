# x.sh LUA [SHOT] [MAXSECONDS]  run, wait until the queue is empty, take a picture
W=~/work/cpc-model-universe; m() { bash $W/mame/m.sh "$1"; }
case "$1" in *.lua) m "loadfile(\"~/work/cpc-model-universe/$1\",\"t\",_ENV)()";; ?*) m "$1";; esac
for i in $(seq ${3:-90}); do r=$(m 'return st()'); case "$r" in *" q0 "*) break;; esac; sleep .5; done; echo "$r"
[ -n "$2" ] && { m "snap('$2')"; }
