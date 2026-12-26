#!/bin/bash
# re.sh - on the machine with the emulator: stops it, starts it again with the program and waits. Settings as for boot.sh.
cd ~/tmp/st-cad-kidron-learn; read a b < pids; touch stop; for i in $(seq 20); do [ -n "$a" ] && kill -0 $a 2>/dev/null || break; sleep .5; done
export AUTO=${AUTO-C:\\STCAD\\ST_CAD.PRG}; setsid nohup tools/boot.sh ${SECS:-10800} > boot.log 2>&1 < /dev/null &
sleep ${WAIT:-16}; cd ~/tmp/st-cad-kidron-learn; cat boot.log pids; python3 tools/h.py home
