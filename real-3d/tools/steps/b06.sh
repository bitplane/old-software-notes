J=$(cd "$(dirname "$0")" && pwd); . $J/lib2.sh
# polyhedron
p j1 808,600,1
p j2 150,300,1
p j3 300,120,1
p j4 420,320,1
p j5 420,320,3
sleep 5; s j6
p j7 300,200,1
sleep 3; s j8
# conical tube
p k1 841,600,1
p k2 150,300,1
p k3 190,300,1
p k4 380,200,1
p k5 395,200,1
sleep 3; s k6
p k7 450,320,1
p k8 450,320,3
sleep 5; s k9
rep r06 j1a j2a j4a j5a j7a k1a k2a k3a k4a k5a k7a k8a k9 -- j4 j6 j8 k4 k6 k9
