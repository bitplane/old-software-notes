J=$(cd "$(dirname "$0")" && pwd); . $J/lib2.sh
s u0 d
# circular tube
s u1 808,565,1
s u2 160,230,1
s u3 190,230,1
s u4 200,330,1
s u5 200,150,1
s u6 400,150,1
s u7 400,330,1
s u8 400,330,3
W=6 s u9
bars bu u0 u1 u2 u3 u4 u5 u6 u7 u8 u9
sheet sb u0 u3 u5 u7 u9 u1
