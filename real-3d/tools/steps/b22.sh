J=$(cd "$(dirname "$0")" && pwd); . $J/lib2.sh
d 760,211,1 sleep:12; s g5
d 644,519,1 sleep:8
d minus sleep:6 808,530,1 sleep:2 200,690,1 sleep:2 215,705,1 sleep:5; s g6
d o sleep:5; s g7
d q sleep:7 804,519,1; sleep 90; s n2
sheet r22 g5 g6 g7 n2
