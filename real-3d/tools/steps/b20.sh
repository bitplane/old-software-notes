J=$(cd "$(dirname "$0")" && pwd); . $J/lib2.sh
d 293,190,1 sleep:3 804,519,1; sleep 45; shot e1
exitr; d 644,519,1 sleep:8; s e2
# AND NOT
clear2; s e3
pair; op 195; s e4
render n1
sheet r20 e1 e2 e3 e4 n1
