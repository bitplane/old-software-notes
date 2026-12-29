J=$(cd "$(dirname "$0")" && pwd); . $J/lib2.sh
p m1 340,300,3
sleep 4; s m2
p m3 340,340,1
p m4 300,340,3
sleep 5; s m5
del w
# pixel tool
p n1 909,565,1
sleep 4; s n2
rep r09 m1a m2 m3a m4a m5 wda wea n1a n1 -- m2 m3 m5 we n2
