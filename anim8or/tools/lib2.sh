. $HOME/work/anim8or/t/lib.sh
# newcube: a new project with a 40x40x40 cube at the origin (material bar shown: view centre 581,410)
newcube() { wm 101; x "w 0.8" "c 45 383" "drag 534 363 628 458" "w 0.4" "c 15 219"; x "d 581 410" "w 0.8"; dl 1007=0 1008=0 1009=0 1002=40 1004=40 1006=40 1 >/dev/null; x "w 0.5"; }
# fld X Y VALUE: replace the text of an edit box by typing
fld() { x "c $1 $2" "k End" "k shift+Home" "t $3" "w 0.3"; }
openf() { wm 102; x "w 1" "t C:\\a8\\$1" "k Return" "w 1.5"; }
# export NAME.ext N : Object > Export, pick the N-th type (0 = 3ds, 1 = obj, 2 = vtx, 3 = c)
export_() { wm 3003; x "w 1" "c 319 247" "w 0.4"; local i; for i in $(seq 1 $2); do x "k Down"; done; x "k Return" "w 0.3"; x "c 196 218" "k ctrl+a" "t C:\\a8\\$1" "k Return" "w 1.5"; nodlg; }
