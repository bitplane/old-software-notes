# in the box: everything as DWG and DXF of each AutoCAD version, through Save As; then open them again
cd ~/work/allycad; export DISPLAY=:1361; D="bash scripts/d.sh"
xdotool key Return; sleep 1
for v in 14:331 2000:374 2004:416 2007:458 13:289; do for x in dwg dxf; do
 [ $v$x = 13:289dwg ] && continue
 $D - "c 180 73" "l WRITEANYFILE" "s 2" "c 450 450" "k ctrl+a" "t C:\\ver\\everything-${v%:*}.$x" "k Return" "s 2" "c 43 75" "s 3" "c 345 ${v#*:}" "c 570 566" "s 2" "c 570 566" "s 3" "k Return" "s 1"
done; done
bash scripts/fresh.sh
sed "s/if sub in (.dxf.,.dwg.)/if 1/" scripts/reopen.py > scripts/reopen-ver.py
mkdir -p prefix/drive_c/verl
for v in 13 14 2000 2004 2007; do for x in dwg dxf; do sed "s/{n}.{ext}/{n}.$x/" scripts/reopen-ver.py > scripts/rv.py; python3 scripts/rv.py ver shots/ver-$x everything-$v; done; done
echo finished
