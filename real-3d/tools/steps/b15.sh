J=$(cd "$(dirname "$0")" && pwd); . $J/lib2.sh
d 564,447,1 sleep:2; del u
p c1 909,462,1
p c2 180,180,1
p c3 240,300,1
sleep 4; s c4
# mirror
p h1 h
p h2 300,120,1
p h3 300,340,1
sleep 3; s h4
p h5 300,340,3
# extend
p x1 x
p x2 360,240,1
p x3 420,240,1
p x4 450,240,1
sleep 3; s x5
p x6 450,240,3
# copy
p y1 c
p y2 Return
sleep 3; s y3
rep r15 h1a h2a h3a h5a x1a x2a x3a x4a x6a y1a y2a -- c4 h4 x2 x5 y1 y3
