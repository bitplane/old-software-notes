# fresh program: white box (cube1), red sphere (sphere1) on its front right edge, lamp, camera at 500 400 1000
J=$(cd "$(dirname "$0")" && pwd); . $J/lib2.sh
d sleep:8 185,241,1 sleep:6
m 449 57 515 114; sleep 2; d 909,462,1 sleep:2 150,130,1 sleep:2 320,300,1 sleep:5
d 808,496,1 sleep:2 320,215,1 sleep:2 400,215,1 sleep:6
m 449 57 492 114; sleep 2; d f sleep:4 160,400,1 sleep:5
d m sleep:3 600,215,1 sleep:2 732,215,1 sleep:5
m 449 57 515 114; sleep 2; d 808,530,1 sleep:2 470,90,1 sleep:2 485,100,1 sleep:5
d m sleep:3 600,215,1 sleep:2 850,215,1 sleep:5
s s0
