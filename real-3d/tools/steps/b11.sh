J=$(cd "$(dirname "$0")" && pwd); . $J/lib2.sh
p o0 422,242,1
p o1 909,565,1
sleep 5
p o2 170,147,1
sleep 6; s o2b
p o3 137,170,1
sleep 5
p o4 160,192,1
p o5 164,314,1
sleep 8; s o6
p o7 150,150,1
p o8 250,250,1
sleep 30; s o9
p o10 350,300,1
sleep 30; s o11
rep r11 o0a o1a o4a o5a o7a o8a o9 o10a o11 -- o2b o4 o6 o7 o9 o11
