# L x1 y1 x2 y2 : line by coordinates.  C x y r [a0 a1] : arc by coordinates.  Keyboard only.
L(){ echo "key alt+l key c sleep 1.5 type $1 key Tab type $2 key Tab type $3 key Tab type $4 key Tab key Tab key space sleep 1"; }
C(){ echo "key alt+a key c sleep 1.5 type $1 key Tab type $2 key Tab type $3 key Tab type ${4:-0} key Tab type ${5:-360} key Tab key Tab key space sleep 1"; }
