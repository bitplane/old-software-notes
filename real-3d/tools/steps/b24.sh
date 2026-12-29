J=$(cd "$(dirname "$0")" && pwd); . $J/lib2.sh
d 760,211,1 sleep:12 644,519,1 sleep:8
for i in 1 2; do d 564,447,1 sleep:2 d sleep:2 160,400,1 sleep:4; done
d q sleep:14 293,190,1 sleep:5; shot m0; d 644,519,1 sleep:8
m 120 57 130 89 220 89; sleep 4
m 449 57 515 114; sleep 2; d 909,462,1 sleep:2 150,130,1 sleep:2 320,300,1 sleep:5
d 808,496,1 sleep:2 320,300,1 sleep:2 475,300,1 sleep:6; m 449 57 492 114; sleep 2; d f sleep:4 160,400,1 sleep:5
s c0
for y in 195 247 221 168 273; do op $y; d q sleep:9 804,519,1; sleep 30; shot op$y; exitr; d 644,519,1 sleep:7; done
d 564,447,1 sleep:2 i sleep:4; s ci
rep r24 c0 -- m0 c0 op195 op247 op221 op168 op273 ci
