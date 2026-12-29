J=$(cd "$(dirname "$0")" && pwd); . $J/lib2.sh
d 564,421,1 sleep:2 564,447,1 sleep:2 d sleep:2 160,400,1 sleep:4 564,447,1 sleep:2 d sleep:2 160,400,1 sleep:4
s z0
pair; s z1
op 168; s z2
d w sleep:8; s z3
d q sleep:8; s z4
rep r18 z2 -- z0 z1 z2 z3 z4
