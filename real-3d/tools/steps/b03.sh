J=$(cd "$(dirname "$0")" && pwd); . $J/lib2.sh
p c0 808,565,1
p c1 180,230,3
p c2 808,565,1
p c3 160,200,1
p c4 200,200,1
p c5 180,260,1
p c6 180,260,3
p c7 180,150,1
p c8 400,150,1
p c9 400,320,1
p c10 400,320,3
sleep 4; s c11
bars bc c0a c0 c1a c2a c2 c3a c4a c5a c6a c6 c7a c8a c9a c10a c10 c11
sheet sc c3 c5 c6 c8 c11 c10
