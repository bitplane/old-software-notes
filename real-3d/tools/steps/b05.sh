J=$(cd "$(dirname "$0")" && pwd); . $J/lib2.sh
del g
# fence
p h0 875,565,1
p h1 120,300,1
p h2 220,130,1
p h3 380,300,1
p h4 380,300,3
sleep 5; s h5
del hd
# polygon
p i0 774,600,1
p i1 150,300,1
p i2 250,120,1
p i3 420,200,1
p i4 380,330,1
p i5 380,330,3
sleep 5; s i6
rep r05 h0a h1a h4a h5 i0a i1a i2a i5a i6 -- ge h3 h5 i4 i6 hde
