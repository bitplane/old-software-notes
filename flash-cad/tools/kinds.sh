# kinds.sh NAME...  draw, group, save each from empty tables
W=$HOME/work/flash-cad; d() { bash $W/s/drv.sh "$@" >/dev/null 2>&1; }
k() { local n=$1 i; for i in $(seq $2); do printf '%s ' $n; done; }
grp() { d k:'period period' k:1 M:55,288 e s:1; }
save() { d k:5 k:1 M:160,256 e M:52,348 e y:$1 k:Return s:1 k:Return s:3 shot:s_$1 k:'period period'; }
menu() { d k:1 M:$1 e s:1; }
line() { d k:Home e f:$1; d k:'period period'; }
for n in "$@"; do bash $W/s/fresh.sh; d k:70
case $n in
 ELLIPSE1) menu 55,208; d shot:m_$n k:Home e f:4,2;;
 POLYGON1) menu 160,208; d shot:m_$n k:Home e f:4,0;;
 CURVE001) menu 266,208; d shot:m_$n k:Home e f:3,3 f:3,-3 f:3,3 k:0 s:1;;
 DASHLN01) menu 55,224; d shot:m_$n k:Home e f:10,0 k:period M:112,347 e k:Home k:"$(k Down 10)" e f:10,0;;
 HATCH001) menu 55,192; d M:414,347 e k:Home e f:4,3 k:'period period'; menu 55,256; d shot:m_$n k:Home k:"$(k Left 20)" k:"$(k Up 15)" e f:16,-12 s:3;;
 GRID0001) menu 266,256; d shot:m_$n k:Home e f:2,1 f:8,4 s:2;;
 TEXTSZ01|TEXTSZ02) d k:5 k:1 M:55,192 e M:590,347 e M:389,275 e; if [ $n = TEXTSZ01 ]; then d y:1 k:Return s:1 y:0.7 k:Return; else d y:2 k:Return s:1 y:1.4 k:Return; fi; d s:1 k:period s:1 k:Home e y:ABC k:Return s:2 k:'period period' k:5;;
esac
d shot:g_$n
case $n in TEXTSZ*) ;; *) grp;; esac
save $n; echo $n done $(date +%T)
done
