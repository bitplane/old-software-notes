# Round 2 driving script (sym). A record of what was clicked, in order; later parts assume the screen left by earlier ones.
export DISP=${DISP:-2754}; source "$(dirname "$0")/drive.sh"
# --- sym1.sh
tool 111; clk 620 190; key alt+e f; sleep 1; key ctrl+r; sleep 1.5; shot g0.png
key alt+f n; sleep 2; key n; sleep 2
tool 244; clk 300 250; clk 396 310; tool 353; clk 348 280; clk 372 280; key Escape
key alt+s c; sleep 2; shot g1.png
typ 'Test symbols'; key Return; sleep 2; shot g2.png
typ 'OURSYMS.LIB'; key Return; sleep 3; shot g3.png
tool 111; drag 250 200 450 360; key alt+s s; sleep 2.5; shot g4.png
# --- sym2.sh
typ 'Test table'; key Tab; typ 'T-1'; key Tab; typ 'Test'; shot h1.png; key Return; sleep 2.5; shot h2.png
# --- sym3.sh
clk 228 234; clk 210 296; sleep 2.5; shot i1.png
key alt+f n; sleep 2; key n; sleep 2
ribbon 221; sleep 2.5; shot i2.png
# --- sym4.sh
clk 230 184; sleep 1.5; shot j1.png
clk 466 278; sleep 2; moveto 300 300; sleep .5; btn; sleep 1.5; shot j2.png
saveas 'C:\T\SYMOWN.FP2'; shot j3.png
key alt+s w; sleep 2; shot j4.png
# --- sym5.sh
clk 228 232; clk 208 296; sleep 1.5; shot k1.png; typ 'C:\T\CATALOG.TXT'; key Return; sleep 2
tool 111; drag 200 180 450 380; key alt+s b; sleep 1.5; clk 600 450; tool 111; clk 254 276; shot k2.png
key ctrl+z; sleep 1; shot k3.png; key Escape
key alt+s c; sleep 1.5; typ 'Spare'; key Return; sleep 1.5; typ 'SPARE.LIB'; key Return; sleep 2
key alt+s r; sleep 1.5; shot k4.png
# --- sym6.sh
clk 204 246; clk 208 296; sleep 1.5; shot l1.png; typ ' two'; key Return; sleep 2
tool 111; drag 270 262 345 340; shot l2.png; key Escape
key alt+s e; sleep 2; shot l3.png; key Escape; sleep .5; key alt+F4 ; sleep .5; shot l4.png
# --- sym7.sh
key alt+f o; sleep 1.5; typ 'C:\T\SYMOWN.FP2'; key Return; sleep 3; shot m1.png
key alt+s d; sleep 2; shot m2.png; key Escape
key alt+s y; sleep 1.5; shot m3.png
# --- sym8.sh
key Escape; key ctrl+o; sleep 2; shot $NEW/testdata/reopened/SYMOWN.png
key alt+f t x; sleep 1.5; key Return; sleep 1.5; typ 'C:\T\SYMOWN.DXF'; key Return; sleep 2
key alt+s d; sleep 2; clk 110 276; sleep 1; clk 230 184; sleep 1; clk 466 278; sleep 2; shot n1.png; key y; sleep 2; shot n2.png
key alt+s y; sleep 1.5; clk 204 246; clk 204 296; sleep 2; shot n3.png; key y; sleep 2; shot n4.png
# --- sym9.sh
key Escape; sleep 1; key alt+f t d; sleep 2.5; shot o0.png; typ 'C:\T\SYMOWN.DXF'; key Return; sleep 2.5; shot o0b.png
key alt+s d; sleep 2; clk 110 276; sleep 1; clk 230 184; sleep 1; clk 466 278; sleep 2; shot o1.png; key y; sleep 2; shot o2.png
# --- sym10.sh
key Escape; sleep 1; key alt+f t d; sleep 2; key Return; sleep 2; typ 'C:\T\SYMOWN.DXF'; key Return; sleep 3
key alt+s d; sleep 2; clk 110 276; sleep 1; clk 230 184; sleep 1; clk 466 278; sleep 2; shot p1.png; key y; sleep 2; shot p2.png
key alt+s y; sleep 1.5; clk 204 246; clk 204 296; sleep 2; shot p3.png; key y; sleep 2; shot p4.png
