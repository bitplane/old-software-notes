# reopen.sh NAME... : in a running MiniCAD: File>Open, type the name, Return, picture R_NAME, close (answer No)
cd $HOME/work/minicad-mac-1
for n in "$@"; do
 bash scripts/act.sh - mi:52,2 s:3 t:$n s:1 k:Return s:5 shot:R_$n cmd:w s:3 c:235,197 s:2
done
