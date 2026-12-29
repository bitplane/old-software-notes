J=$(cd "$(dirname "$0")" && pwd); . $J/lib2.sh
exitr; d 644,519,1 sleep:8
for i in 1 2 3; do d 564,447,1 sleep:2 d sleep:2 160,400,1 sleep:4; done
# A white box, B red sphere whose front reaches past the box face
m 449 57 515 114; sleep 2; d 909,462,1 sleep:2 150,130,1 sleep:2 320,300,1 sleep:4
d 808,496,1 sleep:2 320,300,1 sleep:2 475,300,1 sleep:5; m 449 57 492 114; sleep 2; d f sleep:2 160,400,1 sleep:4
s b0
d q sleep:6 293,190,1 sleep:2 644,519,1 sleep:6
for y in 195 247 141 221 168 273; do op $y; R=28 render op$y; done
s b9
sheet r23 b0 op195 op247 op141 op221 op168 op273 b9
