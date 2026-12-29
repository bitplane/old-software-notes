B=$HOME/work/cpc-volumes/mame; rm -f $B/out.txt; printf '%s\n' "$1" > $B/cmd.tmp; mv $B/cmd.tmp $B/cmd.lua
for i in $(seq 100); do [ -s $B/out.txt ] && break; sleep .2; done; cat $B/out.txt 2>/dev/null || echo NOANSWER
