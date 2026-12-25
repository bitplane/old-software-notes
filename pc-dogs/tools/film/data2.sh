cd ~/tmp/pc-dogs-learn; D=c/DRAWINGS; mv $D/WHEEL44 keep/film/WHEEL44.off; mv $D/WHEEL44.CPS keep/film/WHEEL44.CPS.off
tools/new WHEEL24 w:1 t:k w:.5 l:FA15 l:SY2 w:.4 l:WHEEL.PAR w:1 l:24,8,0 w:12 l:FA40 w:4
tools/new WHEEL40 w:1 t:k w:.5 l:FA15 l:SY2 w:.4 l:WHEEL.PAR w:1 l:40,8,4.5 w:20 l:FA40 w:4
python3 tools/master.py compress WHEEL24 WHEEL40
python3 tools/master.py plot WHEEL12
python3 tools/master.py retrieve WHEEL24 WHEEL40
SER="file file:$HOME/tmp/pc-dogs-learn/ser/WHEEL12.HP" tools/dosrun h_w12 h l:WHEEL12.PLT w:20
tools/pc stop; grep -a -o "AA[^;]*;" ser/WHEEL12.HP | head -8; for n in WHEEL24 WHEEL40; do python3 ~/tmp/pc-dogs-film/pcdogs.py $D/$n --png ~/tmp/pc-dogs-film/data/r_$n.png; done; ls -la ser/WHEEL12.HP $D/WHEEL*; echo done
