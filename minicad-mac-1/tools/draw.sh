# draw.sh NAME... : make test drawings. For each: File>New, the actions, File>Save as, close (Return answers "Save changes?" with Yes).
. $HOME/work/minicad-mac-1/scripts/lib.sh
A=$J/scripts/act.sh
box()  { echo "dc:14,174 s:2 t:$1 k:Tab t:$2 k:Tab t:$3 k:Tab t:$4 k:Return s:3 c:14,102"; }
rec() {
 case $1 in
  plate2) echo "$(box '2"' '4"' '-2"' '1"') dc:14,210 s:2 t:1\" k:Tab t:1\" k:Tab t:-1/2\" k:Tab t:1/2\" k:Return s:3 c:14,102 cmd:a s:1 mi:128,1 s:6 c:333,150 s:3 c:14,120 c:150,370 t:PLATE_4x2 s:1 c:14,102";;
  box4) box '2"' '4"' '-2"' '1"';;
  box3) box '2"' '3"' '-2"' '1"';;
  line) echo "dc:14,156 s:2 t:4\" k:Tab t:0\" k:Tab k:Tab k:Tab t:-2\" k:Tab t:0\" k:Return s:3 c:14,102";;
  oval) echo "dc:14,210 s:2 t:1\" k:Tab t:1\" k:Tab t:-1/2\" k:Tab t:1/2\" k:Return s:3 c:14,102";;
  rrect) echo "dc:14,192 s:2 t:2\" k:Tab t:4\" k:Tab t:-2\" k:Tab t:1\" k:Return s:3 c:14,102";;
  qarc) echo "dc:14,228 s:2 t:2\" k:Tab t:4\" k:Tab t:-2\" k:Tab t:1\" k:Return s:3 c:14,102";;
  fill) echo "$(box '2"' '4"' '-2"' '1"') menu:348,9,363,63 s:2";;
  thick) echo "$(box '2"' '4"' '-2"' '1"') menu:378,9,430,88 s:2";;
  text) echo "c:14,120 c:250,200 t:TEXT_A s:1 c:14,102";;
  dim) echo "$(box '2"' '4"' '-2"' '1"') mi:128,1 s:6 c:333,150 s:3";;
  poly) echo "c:14,282 c:200,150 c:400,150 c:300,300 dc:200,150 s:3 c:14,102";;
  free) echo "c:14,264 down:200,200 m:240,150 m:280,230 m:330,160 m:380,240 up s:3 c:14,102";;
  extr) echo "$(box '2"' '4"' '-2"' '1"') ms:274,9,440,1 s:5";;
  two) echo "$(box '1"' '1"' '-2"' '1"') $(box '1"' '1"' '1"' '1"')";;
  group) echo "$(box '1"' '1"' '-2"' '1"') $(box '1"' '1"' '1"' '1"') cmd:a s:1 cmd:g s:3";;
  sheet) echo "c:14,318 drag:100,150,340,270 s:4 c:14,102 s:2";;
 esac
}
for n in "$@"; do
 bash $A - mi:52,1 s:4 menu:348,9,363,29 s:1 menu:378,9,430,49 s:1 $(rec $n) s:1 mi:52,6 s:4 t:$n s:1 k:Return s:5 shot:D_$n cmd:w s:3 c:235,197 s:3
done
