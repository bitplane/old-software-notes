#!/bin/bash
# can.sh - the practice piece, a small watering can, at the speed of a hand; prints the seconds after each step
cd ~/tmp/sheet-lightning-learn; t0=$(date +%s); step(){ echo "$(( $(date +%s)-t0 )) $1"; shift; }
do_(){ n=$1; shift; python3 tools/sl.py "$@" s:e_$n; echo "$(( $(date +%s)-t0 )) $n"; }
do_ body fresh dia:60 el:60,60,120,100
do_ spout dia:26 c:X at:1,60,60,90,0,-15
do_ taper c:SECTION w:.4 k:Return w:.4 r:100,-20 w:.3 k:F5 w:.3 l:60,138,105 w:.4 L w:.8 k:F5 w:.3 l:0 w:.6 L w:.8 k:F5 w:.3 l:14 w:2.5 k:n w:1
do_ save save:CAN6
do_ cut cut:u
do_ export out:5,CAN6F.HGL
do_ flat c:FLAT w:1 k:Return w:2
