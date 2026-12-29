J=$(cd "$(dirname "$0")" && pwd); . $J/lib2.sh
d q sleep:7; s g1
d 293,190,1 sleep:5; s g2
d 290,229,1 sleep:5; s g3
d 804,519,1; sleep 80; s g4
sheet r21 g1 g2 g3 g4
