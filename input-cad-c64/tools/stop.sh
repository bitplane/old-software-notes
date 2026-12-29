# stop only this job's emulator (the sandbox script in vice.pid and all in it)
cd $HOME/work/input-cad-c64
for p in $(ps -eo pid,args | grep -E "tools/sandbox --display 160 " | grep -v grep | awk '{print $1}'); do kill $p; done; sleep 2; rm -f scripts/mon.sock
