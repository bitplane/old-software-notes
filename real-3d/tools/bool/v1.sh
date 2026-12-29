# the recipe from a fresh start: box, long cylinder, cylinder AND NOT -> cube1, delete cylinder, render
J=$(cd "$(dirname "$0")" && pwd); . $J/lib2.sh
d sleep:5 185,241,1 sleep:3 909,462,1 sleep:1 170,110,1 sleep:1 430,350,1 sleep:2
d 875,496,1 sleep:1 300,230,1 sleep:1 340,230,1 sleep:3 g sleep:1 792,230,1 sleep:1 859,230,1 sleep:1 900,230,1 sleep:3
m 344 57 347 141 430 141 430 193; sleep 1; d 564,471,1 sleep:1 570,699,1 sleep:3
d 564,447,1 sleep:1 d sleep:2 160,370,1 sleep:3; s v0
d q sleep:6 804,519,1 sleep:30 shot:v1
