cd ~/tmp/pc-dogs-learn
A="EMPTY L2 TYPES TABLES PENS ARCS BENDS TEXT2 CORNER POINTS HATCH1 HATCH2 HATCHES GONE GONE2 MOVED PACK1 CHANGE COPIES MIRROR DIM1 DIM2 DIM3 DIM4 DIM5 DIM6 SCALE UNITS UNITM UNITI UNITF A4 VIEWS GRID BIG TILES2 SYMMAKE SYM1 SYM2 ROT2 SYMMAKE2 SYM3 DXF1 PLATE"
P="L2 TYPES PENS ARCS TEXT2 DIM4 HATCH2 PLATE SYM2"; mkdir -p keep/before
for n in $A; do cp c/DRAWINGS/$n keep/before/; done
C=""; for n in $A; do [ -f c/DRAWINGS/$n.CPS ] || C="$C $n"; done
echo compress; timeout 900 python3 tools/master.py compress $C
echo plot; timeout 400 python3 tools/master.py plot $P
echo look; timeout 900 python3 tools/master.py retrieve $A
tools/pc stop; echo done
