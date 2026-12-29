J=$(cd "$(dirname "$0")" && pwd); . $J/lib2.sh
del p
p r1 909,565,1
sleep 4
p r2 160,192,1
p r3 164,314,1
sleep 6
p r4 150,200,1
p r5 450,200,1
sleep 6
p r6 564,447,1
p r7 570,699,1
sleep 35; s r8
del q
d 564,447,1 sleep:2; del t
p c1 909,462,1
p c2 180,180,1
p c3 260,260,1
sleep 5; s c4
# move
p m1 m
p m2 220,220,1
p m3 350,220,1
sleep 5; s m4
rep r13 r5a r8 qea tea c3a m1a m2a m3a m4 -- r8 c4 m4
