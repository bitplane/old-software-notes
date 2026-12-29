T=$(cd "$(dirname "$0")" && pwd)
bash $T/stop.sh; sleep 2; bash $T/up.sh; bash $T/run.sh; sleep 28
bash $T/x "c 295 183" "w 4"; bash $T/fit.sh; sleep 2
bash $T/x "c 18 135" "w 1" "k ctrl+t" "w 3" "d 370 115" "t 3" "d 370 201" "t 0" "d 570 216" "t 0,25" "c 537 327" "w 2" "c 379 103" "w 1" "c 448 56" "w 1" "c 300 500" "w 1" "t x" "t 8" "t y" "t 6" "k Return" "w 3"
bash $T/x "c 46 155" "w 1" "k ctrl+t" "w 3" "d 360 159" "t 0,9" "d 530 159" "t 2" "d 530 229" "t 0" "c 530 400" "w 2" "c 390 500" "w 2" "c 390 470" "w 2"
bash $T/x "c 18 155" "w 1" "k ctrl+t" "w 3" "d 360 159" "t 1,5" "d 530 159" "t 1,2" "d 530 229" "t 0,9" "c 530 400" "w 2" "c 426 311" "w 2" "c 426 285" "w 2"
bash $T/x "c 18 192" "w 1" "k ctrl+t" "w 3" "d 388 170" "t 0,2" "d 388 208" "t 0" "c 388 355" "w 2" "c 379 103" "w 1" "c 421 82" "w 1" "c 301 500" "w 1" "c 551 312" "w 2" "k Delete" "w 1"
bash $T/x "s h1" "c 46 192" "w 1" "k ctrl+t" "w 3" "s h2"
