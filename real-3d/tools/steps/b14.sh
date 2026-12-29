J=$(cd "$(dirname "$0")" && pwd); . $J/lib2.sh
# move to
p k1 k
p k2 250,230,1
sleep 3; s k3
p k4 250,230,3
# size: centre, hold, new size
p s1 s
p s2 250,230,1
p s3 300,230,1
p s4 350,230,1
sleep 3; s s5
p s6 350,230,3
# stretch
p g1 g
p g2 250,230,1
p g3 350,230,1
p g4 420,230,1
sleep 3; s g5
p g6 420,230,3
# rotate
p a1 a
p a2 250,230,1
p a3 400,230,1
p a4 360,140,1
sleep 3; s a5
p a6 360,140,3
rep r14 k1a k2a k4a s1a s2a s3a s4a g1a g2a g3a g4a a1a a2a a3a a4a a6a -- k3 s5 g5 a5 s3 a3
