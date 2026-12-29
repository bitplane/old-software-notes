# Round 2 driving script (edit). A record of what was clicked, in order; later parts assume the screen left by earlier ones.
export DISP=${DISP:-2754}; source "$(dirname "$0")/drive.sh"
# --- edit1.sh
tool 244; clk 150 200; clk 250 260
tool 407; clk 400 200; clk 400 300; clk 550 300; moveto 500 280; rclk; key Escape
tool 111; clk 150 230; shot a1.png
drag 150 230 150 430; shot a2.png
key ctrl+c; moveto 620 200; key ctrl+v; sleep 1; shot a3.png
btn; sleep 1; shot a4.png
ribbon 539; sleep 1; shot a5.png
ribbon 571; sleep 1; shot a6.png
tool 111; clk 400 250; shot a7.png
key h; sleep 1; shot a8.png
# --- edit2.sh
tool 111; clk 628 190; shot b1.png
key c; sleep .8; moveto 150 420; shot b2.png
ribbon 501; sleep 1; moveto 150 400; shot b3.png
btn; sleep 1; shot b4.png
tool 111; clk 475 250; shot b5.png
key h; sleep 1.5; shot b6.png
key v; sleep 1.5; shot b7.png
rclk; sleep 1; shot b8.png
# --- edit3.sh
tool 111; clk 620 190; shot c1.png
key ctrl+c; sleep .5; moveto 150 420; key ctrl+v; sleep 1; btn; sleep .8; shot c2.png
tool 111; drag 360 180 600 330; sleep .8; shot c3.png
key h; sleep 1.5; shot c4.png
key v; sleep 1.5; shot c5.png
rclk; sleep 1; shot c6.png
key Escape; sleep .5; key Delete; sleep 1; shot c7.png
ribbon 539; sleep 1; shot c8.png
# --- edit4.sh
tool 111; drag 360 160 600 320; key s; sleep 1.5; shot d1.png
clk 550 266; moveto 650 380; sleep .8; shot d2.png
btn; sleep 1; shot d3.png
tool 111; drag 360 160 700 420; key r; sleep 1; clk 406 186; moveto 500 320; sleep .8; shot d4.png
btn; sleep 1; shot d5.png
# --- edit5.sh
ribbon 539; sleep 1; key Escape
tool 111; drag 360 160 600 330; key s; sleep 1; clk 548 294; moveto 640 380; sleep .8; shot e1.png
btn; sleep 1; shot e2.png
tool 111; drag 80 360 240 480; key a; sleep 1; shot e3.png
clk 122 388; moveto 90 330; sleep .8; btn; sleep 1; shot e4.png
tool 326; clk 200 150; clk 300 150; sleep 1; typ 'ROOM A'; key Return; sleep 1.5; key Escape
tool 111; clk 200 150; sleep .8; key t; sleep 1.5; shot e5.png
key End; typ ' 2'; key Return; sleep 1.5; shot e6.png
# --- edit6.sh
key Escape
tool 111; drag 80 360 240 480; key a; sleep 1; clk 106 384; moveto 60 320; sleep .8; btn; sleep .8; rclk; sleep .8; shot f1.png
tool 111; drag 380 180 690 420; shot f2.png
key alt+e b; sleep 1.5; key ctrl+r; sleep 2; shot f3.png
tool 111; drag 380 180 690 420; key alt+e l; sleep 1.5; shot f4.png
tool 111; drag 30 290 240 480; key ctrl+x; sleep 1; shot f5.png
tool 138; clk 100 520; clk 350 520; key Return; sleep 1; key Escape; sleep .5; shot f6.png
tool 111; clk 200 520; sleep .8; key alt+e w; sleep 1; shot f7.png
clk 340 520; moveto 450 480; sleep .8; btn; sleep 1; shot f8.png
