# env.sh - settings shared by the scripts here. Override W (work folder) or N (display number) if needed.
: "${W:=$HOME/tmp/oc-try-pc-quilt}"
: "${N:=2520}"
export W N
export WINEPREFIX="$W/prefix"
