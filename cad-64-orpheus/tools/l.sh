W=$HOME/work/cad-64-orpheus; S=$W/scripts; export DISPLAY=:142; cd $W
d(){ bash $S/drive.sh "$@"; }
dn(){ local i; for i in $(seq ${1:-1}); do d j:down:0.22 w:1.2; done; }
up(){ local i; for i in $(seq ${1:-1}); do d j:up:0.22 w:1.2; done; }
fr(){ d j:fire:0.3 w:${1:-2}; }
# sheet NAME... -> m.png
mt(){ (cd $W/shots && montage -label %f -tile ${T:-4x} -geometry 360x272+3+3 "${@/%/.png}" ../m.png); }
mon(){ bash $S/monc.sh "$@" >/dev/null 2>&1; }
snap(){ mon "dump \"$W/snap/$1.vsf\""; sleep 1; }
back(){ mon "undump \"$W/snap/$1.vsf\"" "resourceset \"JoyPort2Device\" \"1\"" "resourceset \"JoyDevice2\" \"2\"" "resourceset \"KeySetEnable\" \"1\""; sleep 2; }
att(){ mon "attach \"$W/$1\" 8"; }
# from MAIN MENU (hand at top), never visited SAVE/LOAD: $1 = down from floppy (1 screen, 2 figure), $2 name, $3 disk
savef(){ att $3; dn 4; fr 3; dn 1; fr 3; fr 3; d s:sm-$2$1; dn $1; fr 4; d t:$2 w:2 s:sn-$2$1 k:Return w:2 warp w:12 warp w:2; }
# afterwards, switch to LOAD and load the same file back (closes it)
loadb(){ fr 2; up 4; dn 1; fr 3; d s:lm-$2$1; dn $1; fr 4; d t:$2 w:2 k:Return w:2 warp w:12 warp w:2 s:ld-$2$1; }
# from AMEND: VIEW FIGURE without drawing, then back arrow to MAIN MENU
amain(){ dn 2; fr 4; dn 7; fr 4; }
