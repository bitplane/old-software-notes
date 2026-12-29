J=$(cd "$(dirname "$0")" && pwd); . $J/lib2.sh
p q0 694,699,1
p q1 808,462,0 ; p q1b 909,496,0
p q2 909,462,1
p q3 90,360,1
p q4 110,380,1
sleep 6; s q5
p q6 909,565,1
sleep 5; s q6b
p q7 170,147,1
sleep 5
p q8 160,192,1
p q9 164,314,1
sleep 6
p q10 150,150,1
p q11 350,290,1
sleep 6
p q12 564,447,1
p q13 570,699,1
sleep 40; s q14
rep r12 q6a q9a q11a q12a q13a q14 -- q5 q6b q12 q14
