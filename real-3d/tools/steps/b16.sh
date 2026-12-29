J=$(cd "$(dirname "$0")" && pwd); . $J/lib2.sh
p n1 n
sleep 3; s n2
p n3 @box
p n4 Return
sleep 3; s n5
p v1 v
sleep 3; s v2
d 300,500,3 sleep:2
mh col1 449,57 460,90
m 449 57 520 112
shot col2
p f1 f
sleep 3; s f2
p i1 i
sleep 4; s i2
rep r16 n1a n3a n4a v1a f1a i1a -- n2 n5 v2 col1 f2 i2
