# run.sh: source and drive the running program; argument file holds the steps
J=try-cpc-cobra-3d-studio; W=$HOME/tmp/oc-$J; cd $W
D=168; . $W/kit/cpc-drive.sh; cpc_focus
e() { tap Return; sleep ${1:-2}; }
s() { shot $W/shots/$1.png; }
k() { local x; for x in "$@"; do tap $x; sleep 1.2; done; }
pt() { typ $1; e 1.5; typ $2; e 1.2; typ $3; e 1.2; typ $4; e 1.8; }
. "$1"
