# plot.sh ICONX ICONY NAME - drop the driver icon on the Plot box, plot the open drawing to $.D.NAME
. "$(dirname "$0")/env.sh"; cd $W; export P=b
bash tools/d.sh a:97,730 w:2 g:$1,600,212 w:2 c:636,508 w:1 c:484,307 w:1 c:680,306 w:2 c:738,360 w:1 "u:HostFS::HostFS.\$.D.$2" k:Return w:2 s:p_$2 c:670,379 w:5 s:q_$2 c:632,478 w:1
