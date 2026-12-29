W=$HOME/work/cad-64-orpheus; S=$W/scripts; export DISPLAY=:142
d(){ bash $S/drive.sh "$@"; }
# one menu step down / up, fire
dn(){ for i in $(seq ${1:-1}); do d j:down:0.2 w:1; done; }
up(){ for i in $(seq ${1:-1}); do d j:up:0.25 w:1; done; }
fr(){ d j:fire:0.3 w:${1:-2}; }
# fresh program: triangle (start point, right-down, left), closed; ends in AMEND FIGURE
tri(){ bash $S/restart.sh >/dev/null 2>&1; fr; fr; d j:right:1.2 j:down:0.8 w:0.8; fr; fr 3; d j:left:1.8 w:0.8; fr; fr 3; fr; dn; fr 4; }
# montage NAME... -> m.png
mt(){ cd $W/shots && montage -label %f -tile ${T:-3x} -geometry 480x362+4+4 "${@/%/.png}" /tmp/m.png && cp /tmp/m.png ../m.png; cd $W; }
# triangle with a second slice (default depth), drawn in 3D view (eye); ends with white hand in VIEW FIGURE
prism(){ tri; fr 4; fr 4; dn 2; fr 4; dn 5; d j:fire:0.3 w:25; }
att(){ bash $S/monc.sh "attach \"$W/$1\" 8" >/dev/null; sleep 1; }
# from any fresh start to MAIN MENU (a throw-away triangle on the way)
tomain(){ tri; dn 2; fr 4; dn 7; fr 4; }
# from MAIN MENU: SAVE/LOAD, disk, load (hand is left in the menu)
toload(){ dn 4; fr 4; dn 1; fr 3; }
# from MAIN MENU: save to fig.d64; $1: 1 = screen (.scr), 2 = figure (.fig); $2 name
save(){ att fig.d64; up 8; dn 4; fr 4; up 8; dn 1; fr 3; fr 3; dn $1; fr 4; d t:$2 w:1 s:sv-$2 k:Return w:40; }
