# Round 2 driving script (op). A record of what was clicked, in order; later parts assume the screen left by earlier ones.
export DISP=${DISP:-2754}; source "$(dirname "$0")/drive.sh"
# --- op1.sh
key alt+f s; sleep 2
key alt+f t d; sleep 2; key Return; sleep 2; typ 'C:\T\LEVELS2.DXF'; key Return; sleep 3
key alt+o p Return; sleep 1.5; clk 200 190; clk 500 190; clk 500 400; clk 200 400; rclk; sleep 2; shot C1.png; key Escape; sleep .5; key Escape
key alt+o p p Return; sleep 1.5; shot C2.png; clk 200 190; sleep 1.5; shot C3.png; key Return; sleep 1; key alt+o f; moveto 400 190; sleep 1; shot C4.png
# --- op2.sh
key alt+o t f; sleep 2; shot E1.png; key alt+o t d; sleep 2; shot E2.png; key alt+o t l; sleep 1.5
key alt+o s alt+o r alt+o b; sleep 2; shot E3.png; key alt+o s alt+o r alt+o b; sleep 2
key alt+o x; sleep 2; shot E4.png; key Escape
