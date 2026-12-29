# Round 2 driving script (st). A record of what was clicked, in order; later parts assume the screen left by earlier ones.
export DISP=${DISP:-2754}; source "$(dirname "$0")/drive.sh"
# --- st1.sh
key alt+f n; sleep 2.5
tool 138; clk 150 250; clk 450 250; key Return; sleep 1; key Escape
tool 111; clk 300 245; sleep .8; clk 596 79; sleep 2; shot q1.png; key alt+F4; sleep 1
for k in a d f r w i p; do key alt+f e $k; sleep 2; shot q_$k.png; key alt+F4; sleep 1; done
shot q9.png
# --- st2.sh
key alt+f e f; sleep 2; clk 202 270; sleep 1.5; shot r1.png
typ 'Test slab'; key Return; sleep 1.5; shot r2.png
# --- st3.sh
clk 290 270; sleep 1.5; shot s1.png; key y; sleep 1.5; key alt+F4; sleep 1.5
ribbon 159; clk 290 243; sleep 1; moveto 300 243; btn; sleep 1.5; key Escape; shot s2.png
tool 111; clk 312 252; sleep 1; clk 596 79; sleep 2; shot s3.png; key Escape; sleep .5; key alt+F4; sleep 1
ribbon 58; clk 150 450; moveto 400 450; btn; sleep 1.5; key Escape
tool 111; drag 120 380 440 520; clk 596 79; sleep 2; shot s4.png; key alt+F4; sleep 1
ribbon 121; clk 150 540; moveto 400 540; btn; sleep 1.5; key Escape
tool 111; drag 120 520 440 570; clk 596 79; sleep 2; shot s5.png; key alt+F4; sleep 1
ribbon 89; shot s6.png; key Escape
# --- st4.sh
key alt+f n; sleep 2; key n; sleep 2.5
ribbon 58; clk 150 350; clk 400 350; sleep 1.5; shot t1.png; key Escape
tool 111; drag 110 260 450 420; sleep 1; clk 596 79; sleep 2; shot t2.png
# --- st5.sh
clk 430 390; sleep 1
key alt+f n; sleep 2; key n; sleep 2.5
ribbon 89; clk 200 300; clk 260 300; clk 260 300; clk 200 240; sleep 1.5; key Escape
tool 111; drag 110 180 450 420; sleep 1; clk 596 79; sleep 2; shot u1.png; key Escape; sleep 1; shot u1b.png
# --- st6.sh
key alt+f n; sleep 2; key n; sleep 2.5
tool 138; clk 150 250; clk 450 250; key Return; sleep 1; key Escape
ribbon 159; clk 290 243; sleep 1; clk 290 243; sleep 1.5; shot v1.png
tool 111; clk 282 235; sleep 1; shot v2.png; clk 596 79; sleep 2; shot v3.png; key Escape; sleep 1
ribbon 121; clk 150 450; clk 400 450; sleep 1.5; key Escape; tool 111; drag 120 420 440 480; clk 596 79; sleep 2; shot v4.png; key Escape
# --- st7.sh
key alt+f n; sleep 2; key n; sleep 2.5
tool 138; clk 150 250; clk 650 250; key Return; sleep 1; key Escape
ribbon 159; clk 250 243; sleep 1; clk 250 243; sleep 1.5; clk 596 79; sleep 2; shot w1.png; key Escape; sleep 1
ribbon 190; clk 480 243; sleep 1; clk 480 243; sleep 1.5; clk 596 79; sleep 2; shot w2.png; key Escape; sleep 1
ribbon 260; sleep 1; shot w3.png; key Escape
