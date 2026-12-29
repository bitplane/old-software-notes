# helpers to build step lists: source from mk scripts
S=()
step() { S+=("$@"); }
node() { S+=('=N|.7' "$1|.7" "$2|.7" "$3|2.5"); }
save() { S+=('SYS|4' '!Return|.7' '!Return|.7' '!Return|.7' "=$1|1" '!Return|3' 'SAV|11'); }
run() { bash $HOME/work/cpc-cao-loriciels/drv.sh "$@"; }
