J=$(cd "$(dirname "$0")" && pwd); . $J/lib2.sh
d 185,241,1 sleep:8
s t0
s t1 774,565,1
s t2 298,120,1
s t3 298,330,1
s t4 340,140,1
s t5 400,230,1
s t6 340,300,1
s t7 340,300,3
W=6 s t8
bars bt t1 t2 t3 t4 t5 t6 t7 t8
sheet sa t0 t4 t6 t8
