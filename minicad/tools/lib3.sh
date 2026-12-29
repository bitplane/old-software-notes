. ./lib.sh
# tool buttons: T col row  (col 0 left 805, 1 right 835; row 0 = y81 ... 10 = y301)
T(){ c $((805+30*$1)) $((81+22*$2)) 1; }
F(){ fly $((805+30*$1)) $((81+22*$2)) $((805+30*$1+6+27*$3)); }
ar(){ T 1 0; }
line(){ T 1 2; c $1 $2; c $3 $4; }
rect(){ T 1 3; c $1 $2; c $3 $4; }
oval(){ T 1 4; c $1 $2; c $3 $4; }
selall(){ ar; k ctrl+a; }
wipe(){ ar; k ctrl+a; k Delete; }
none(){ ar; c 700 490 1; }
