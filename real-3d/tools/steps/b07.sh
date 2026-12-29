J=$(cd "$(dirname "$0")" && pwd); . $J/lib2.sh
del x
d 564,447,1 sleep:2; del y
p j1 808,600,1
p j2 180,150,1
p j3 380,150,1
p j4 380,320,1
p j5 180,320,1
p j6 180,320,3
p j7 280,235,1
p j8 300,235,1
sleep 4; s j9
s j10
p j11 564,447,1
p j12 d; p j13 160,200,1
p k1 841,600,1
p k2 150,250,1
p k3 180,250,1
p k4 380,200,1
p k5 395,200,1
sleep 5; s k6
rep r07 j1a j6a j7a j8a j9 k1a k2a k3a k4a k5a k6 -- ye j5 j9 k2 k4 k6
