J=$(cd "$(dirname "$0")" && pwd); . $J/lib2.sh
p n3 137,170,1
sleep 6; s n4
p n5 137,126,1
p n6 164,314,1
sleep 6; s n7
p n8 180,150,1
p n9 380,320,1
sleep 25; s n10
rep r10 n3a n5a n6a n8a n9a n10 -- n4 n5 n7 n8 n10
