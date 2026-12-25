#!/bin/bash
# data.sh - on the machine with the emulator, after the take: the drawings on the way, two more wheels, packing, plots, plotter output, and pictures after reopening
cd ~/tmp/pc-dogs-learn; D=c/DRAWINGS; mkdir -p keep/film
for n in MANGLE20 MANGLE18 MANGLE11 WHEEL12 WHEEL44; do [ -e $D/$n ] && mv $D/$n keep/film/$n.old; done
BASE="l:FA15 l:LT3 l:LN5 l:X=4.5,Y=6 l:A=0,L=3.75 l:A=360 l:X=10.5,Y=6 l:A=0,L=2.25 l:A=360 l:AC l:LN2 l:X=.2,Y=6 l:X=12.9,Y=0 l:X=4.5,Y=1.2 l:X=0,Y=9.2 l:X=10.5,Y=1.2 l:X=0,Y=8 l:AC l:LT1 l:SY2 w:.4 l:WHEEL.PAR w:1 l:30,4.5,0 w:16 l:VS1 w:.4 l:0,1 w:3 l:SY2 w:.4 l:WHEEL.PAR w:1"
tools/new MANGLE20 w:1 t:k w:.5 $BASE l:20,10.5,9 w:12 s:c_20 l:FA40 w:4
tools/new MANGLE18 w:1 t:k w:.5 $BASE l:18,10.5,10 w:12 s:c_18 l:FA40 w:4
tools/new MANGLE11 w:1 t:k w:.5 $BASE l:18,11,10 w:12 s:c_11 l:FA40 w:4
tools/new WHEEL12 w:1 t:k w:.5 l:FA15 l:SY2 w:.4 l:WHEEL.PAR w:1 l:12,8,0 w:9 s:c_w12 l:FA40 w:4
tools/new WHEEL44 w:1 t:k w:.5 l:FA15 l:SY2 w:.4 l:WHEEL.PAR w:1 l:44,8,5 w:22 s:c_w44 l:FA40 w:4
tools/pc stop; for n in MANGLE MANGLE20 MANGLE18 MANGLE11 WHEEL12 WHEEL44; do cp $D/$n keep/film/; done
python3 tools/master.py compress MANGLE MANGLE20 MANGLE18 MANGLE11 WHEEL12 WHEEL44
python3 tools/master.py plot MANGLE
python3 tools/master.py retrieve MANGLE20 MANGLE18 MANGLE11 WHEEL12 WHEEL44
printf 'path c:\\;c:\\pcdogs;z:\\\r\ndate 01/01/1988\r\ncd \\drawings\r\nhpgl\r\n' > c/H.BAT
SER="file file:$HOME/tmp/pc-dogs-learn/ser/MANGLE.HP" tools/dosrun h_mangle h l:MANGLE.PLT w:75
tools/pc stop; echo done
