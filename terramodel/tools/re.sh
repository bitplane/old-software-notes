# re.sh PRO : stop (if running), start, maximize, open C:\d\PRO
W=$HOME/work/terramodel
x=$W/tools/x
bash $W/tools/stop.sh; sleep 2
bash $W/tools/start.sh 28
$x "c 990 16" "w 2" "c 18 41" "w 2" "c 41 78" "w 5" "c 200 877" "w 1" "t C:\\d\\$1" "w 1" "k Return" "w 5" "c 290 925" "t a" "k Return" "w 2" "s re"
