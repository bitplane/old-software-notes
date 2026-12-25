cd ~/tmp/pc-dogs-learn; mkdir -p keep/junk5 keep/plt2; mv c/DRAWINGS/RACK c/DRAWINGS/RACK12 c/DRAWINGS/RACK.PAR keep/junk5/; cp keep/rack.par c/DRAWINGS/RACK.PAR
for n in L2 TYPES PENS ARCS TEXT2 DIM4 HATCH2 PLATE SYM2; do mv c/DRAWINGS/$n.PLT keep/plt2/; done
printf 'path c:\\;c:\\pcdogs;z:\\\r\ndate 01/01/1988\r\ncd \\pcdogs\r\npcdogfre/r 2048\r\n' > c/D.BAT
tools/new RACK t:k w:.5 l:SY2 w:.4 l:RACK.PAR w:1.5 l:8,3,6 w:6 s:b_rack l:FA40 w:3
tools/new RACK12 t:k w:.5 l:SY2 w:.4 l:RACK.PAR w:1.5 l:12,3,6 w:8 s:b_rack12 l:FA40 w:3
python3 tools/master.py compress RACK RACK12
python3 tools/master.py plot L2 TYPES PENS ARCS TEXT2 DIM4 HATCH2 PLATE SYM2
tools/pc start 10 D >/dev/null; sleep 4; export DISPLAY=:611; xdotool mousemove 600 400 click 1; sleep .3
python3 tools/dogs.py l:XX w:2.5 60,112 w:1.2 l:PLATE w:4 t:k w:.5 l:VS1 l:1,0 l:FA1 w:2 l:VS9 "l:X=55,Y=40" "l:X=135,Y=95" w:2 s:zo1 l:FA40 w:3
tools/pc stop; echo done
