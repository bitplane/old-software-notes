# box: bash m.sh FILE.lua [seconds]
B=~/work/JOB/mame; rm -f $B/out.txt; cp "$1" $B/cmd.tmp; mv $B/cmd.tmp $B/cmd.lua
for i in $(seq $((${2:-60}*10))); do [ -s $B/out.txt ] && break; sleep .1; done; cat $B/out.txt 2>/dev/null || echo NOANSWER
