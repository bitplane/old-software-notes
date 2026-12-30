# restart the program and run the take
cd ~/work/inquire-design; S=$OLDCAD/tools/box
$S bash -c 'p=$(cat ~/work/inquire-design/pid.take 2>/dev/null); [ -n "$p" ] && grep -q take.py /proc/$p/cmdline 2>/dev/null && kill $p'
bash restart.sh 18; exec $S timeout 1700 bash -c 'echo $$ >~/work/inquire-design/pid.take; exec python3 ~/work/inquire-design/tools/take.py'
