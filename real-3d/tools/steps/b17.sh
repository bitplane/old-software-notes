J=$(cd "$(dirname "$0")" && pwd); . $J/lib2.sh
p f2 160,200,1
# locate: make a group with the fence, then move cube5box into it
p w1 875,565,1
p w2 330,330,1
p w3 380,260,1
p w4 450,330,1
p w5 450,330,3
sleep 4; s w6
# explode the group we are in
p j1 j
p j2 390,300,1
p j3 420,300,1
p j4 470,300,1
sleep 5; s j5
p j6 470,300,3
d 564,421,1 sleep:2
# locate
d 564,471,1 sleep:2
p l1 l
sleep 3; s l2
p l3 564,447,1
p l4 570,699,1
sleep 4; s l5
xdotool mousemove 449 57; sleep .5; xdotool mousedown 3; sleep 3; shot col1; xdotool mousemove 460 90; sleep 1.5; shot col2; xdotool mousemove 700 600; sleep .5; xdotool mouseup 3; sleep 1
rep r17 f2a w6 j1a j2a j3a j4a j6a l1a l3a l4a -- w6 j5 l2 l5 col1 col2
