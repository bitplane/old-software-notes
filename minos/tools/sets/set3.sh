#!/bin/bash
# set3 - parts from the library PARTS (C:\WORK\PARTS.CLB, made by hand before with BRACKET and WEDGE): copies and links
cd ~/tmp/minos-learn; T=tools/make
LIB=(f:TOP w:.4 f:CNLB w:.5 134,768 w:.4 k:Return w:.4 z)
$T cell-copy "${LIB[@]}" f:RETR w:.5 167,781 w:.4 shot:zu0 k:Return w:.5 shot:zu1 z
X=(f:XRET w:.5 167,781 w:.4 shot:zu2 k:Return w:.5 shot:zu3 z)
$T cell-link "${LIB[@]}" "${X[@]}"
$T cell-link-moved "${LIB[@]}" "${X[@]}" f:MOVE T:20,4 "L:0,0,0 -30,10,5" w:.3 shot:zu4 k:Return z
$T cell-link-turned "${LIB[@]}" "${X[@]}" f:ROTA T:20,4 "L:0,-10,0 0,-10,1" V:90 k:Return z shot:zu5
$T cell-link-mirrored "${LIB[@]}" "${X[@]}" f:SYM T:20,4 "L:0,-20,0 1,-20,0 0,-20,1" k:Return z shot:zu6
$T cell-link-scaled "${LIB[@]}" "${X[@]}" f:SCAL T:20,4 V:0.5 row:6 P:30,30,0 k:Return z shot:zu7
