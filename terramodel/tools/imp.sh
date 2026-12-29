# imp.sh NAME SRC : (New dialog) File > New done first; name it, AutoCAD import of C:\d\SRC, zoom all, shot
W=$HOME/work/terramodel
x=$W/tools/x
[ -n "$3" ] && $x "c 31 37" "w 1" "c 45 57" "w 4"
$x "t $1" "k Return" "w 4" "c 31 37" "w 1" "m 60 215" "w 1" "m 330 215" "c 340 373" "w 5" "t C:\\d\\$2" "c 418 281" "w 7" "s ok_$1" "c 642 512" "w 2" "c 512 281" "w 2" "c 290 925" "t a" "k Return" "w 3" "s $1"
