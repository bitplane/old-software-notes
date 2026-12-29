# Round 2 driving script (vw). A record of what was clicked, in order; later parts assume the screen left by earlier ones.
export DISP=${DISP:-2754}; source "$(dirname "$0")/drive.sh"
# --- vw1.sh
key alt+f n; sleep 2; key n; sleep 2.5
tool 138; clk 250 250; clk 450 250; key Return; sleep 1; clk 450 250; clk 450 400; key Return; sleep 1; key Escape
tool 244; clk 300 300; clk 390 360; key Escape
key ctrl+t; sleep 1; shot x1.png
key ctrl+i; sleep 2; shot x2.png
key ctrl+e; sleep 2; shot x3.png
key ctrl+o; sleep 2; key ctrl+w; sleep 1; clk 250 200; moveto 450 350; btn; sleep 2; shot x4.png
key ctrl+e; sleep 1.5; key ctrl+d; sleep 1; key End shift+Home; typ "2'"; key Return; sleep 1.5; key ctrl+s; sleep 1; shot x5.png
key ctrl+g; sleep 1.5; shot x6.png
key ctrl+l; sleep 1.5; shot x7.png
# --- vw2.sh
clk 258 194; clk 394 146; sleep 1.5; shot y1.png
key ctrl+l; sleep 1.5; clk 186 270; clk 394 146; sleep 1.5
key ctrl+z; sleep 1.5; key End shift+Home; typ "8'"; key Return; sleep 1.5; key ctrl+g ctrl+s; sleep 1; shot y2.png
key alt+v b; sleep 2; shot y3.png
# --- vw3.sh
clk 162 154; sleep .5; shot z1.png; clk 186 300; sleep 2; shot z2.png
tool 218; clk 200 450; clk 600 450; key Escape; sleep .5; shot z3.png
key ctrl+l; sleep 1.5; clk 266 204; clk 394 146; sleep 1.5; shot z4.png
key ctrl+z; sleep 1.5; shot z5.png; typ "8'"; key Return; sleep 2; shot z6.png
# --- vw4.sh
key alt+v b; sleep 1.5; clk 162 140; clk 186 300; sleep 2; shot A1.png
key ctrl+l; sleep 1.5; clk 186 270; sleep .5; clk 394 162; sleep 1.5; shot A2.png
key ctrl+z; sleep 1.5; typ "4'"; shot A3.png; key Return; sleep 2; shot A4.png
saveas 'C:\T\LEVELS.FP2'
key alt+f t d; sleep 2; key Return; sleep 2; typ 'C:\T\LEVELS.DXF'; key Return; sleep 3; shot A5.png
# --- vw5.sh
key ctrl+l; sleep 1.5; shot B1.png; clk 188 276; sleep 1; shot B2.png; clk 394 164; sleep 2; key ctrl+r; sleep 1.5; shot B3.png
