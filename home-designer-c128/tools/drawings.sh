cd $HOME/work/home-designer-c128; . scripts/lib.sh
rm -f shots/z_*.png
prev=horlen
after_load() { case $1 in
  box|arc|arcfull) v 'ver' 2; case $1 in box) pt 90 40 2;; *) pt 100 60 2;; esac; shot s_ver_$1; ret 2;;
  line) v 'ver' 2; pt 90 65 2; shot s_ver_$1; ret 2;;
  layer2) v 'exc 2' 3; v 'rep' 6; shot z_exc; v 'inc 2' 3; v 'rep' 6; shot z_inc;;
  esac; }
cycle() { boot disks/work.d64 disks/draw.d64
  if [ -n "$prev" ]; then v 'new' 2; v "loa $prev" 9; ret 2; v 'rep' 6; shot r_$prev; v 'sta' 3; shot s_$prev; ret 2; after_load $prev; fi
  if [ -n "$1" ]; then v 'new' 2; draw_$1; redraw; shot n_$1; v "fil $1" 8; ret 2; fi
  prev=$1; echo "done $1"; }
lin() { v "ins lin$1" 1.5; pt $2 $3 1; pt $4 $5 1; ret 1.5; }
one() { lin '' 40 40 140 90; }
draw_line() { one; }
draw_line2() { lin '' 40 40 140 120; }
draw_hor() { lin ' hor' 40 40 140 90; }
draw_horlen() { lin ' hor len 5' 40 40 140 90; }
draw_ver() { lin ' ver' 40 40 140 90; }
draw_verlen() { lin ' ver len 3' 40 40 140 90; }
draw_box() { v 'ins box' 1.5; pt 40 40 1; pt 140 90 1; ret 1.5; }
draw_arc() { v 'ins arc' 1.5; pt 60 100 1; pt 100 60 1; pt 140 100 1; ret 1.5; }
draw_arc12() { v 'sel cir 12' 2; ret 1; draw_arc; }
draw_arcfull() { v 'ins arc' 1.5; pt 60 90 1; pt 100 60 1; pt 60 90 1; ret 1.5; }
draw_moved() { one; v 'tra' 2; pt 90 65 1; kb ';' 2; pt 90 65 1; pt 90 105 1; ret 2; }
draw_copied() { one; v 'tra copy' 2; pt 90 65 1; kb ';' 2; pt 90 65 1; pt 90 105 1; ret 2; }
draw_rot90() { one; v 'rot 90' 2; pt 90 65 1; kb ';' 2; pt 90 65 1; ret 2; }
draw_mirror() { one; v 'mir' 2; pt 90 65 1; kb ';' 2; pt 160 20 1; pt 160 140 1; ret 2; }
draw_layer2() { one; v 'sel lay 2' 2; lin '' 40 120 140 120; v 'sel lay 1' 2; }
draw_text() { v 'ins lib xfer' 6; shot t_4; pt 40 60 4; shot t_5; ret 4; shot t_6; }
for d in line box arc ver layer2; do cycle $d; done
cycle ''
v 'zoo all' 8; shot z_all; v 'sel vie' 3; v 'zoo' 2; pt 30 30 2; pt 110 80 2; ret 6; v 'rep' 6; shot z_win; v 'zoo' 8; shot z_back
mon 'detach 9'; sleep 2; stop
for f in line line2 hor horlen ver box arc layer2; do c1541 disks/draw.d64 -read "$f,s" files/d_$f >/dev/null 2>&1; done
kill $(cat openbox.pid) $(cat xvfb.pid)
echo FINISHED
