# source in the box from a step script; TOOLS = this folder
export DISPLAY=:120; R="bash $(dirname "${BASH_SOURCE[0]}")/d.sh"
new(){ $R m:87,9 w:1 c:115,27 w:2 c:355,247 w:3; }
prim(){ $R c:30,230 w:1 c:$1 w:2 t:$3 c:320,$2 w:1 c:276,369 w:5; }
save(){ $R m:87,9 w:1 c:115,59 w:3 k:Escape t:$1.3d2 k:Return w:5 s:sv_$1; }
