W=$HOME/work/flash-cad; d() { bash $W/s/drv.sh "$@" >/dev/null 2>&1; }
r() { local s=''; for i in $(seq $1); do s="$s $2"; done; echo $s; }
save() { d k:'period period' k:1 M:160,256 e M:52,348 e y:$1 k:Return s:1 y:plate k:Return s:3 k:'period period'; }
rect() { d k:1 M:55,192 e M:414,347 e k:Home e f:${1:-4,2} k:'period period'; }   # CE 1P, centre at Home
S() { d shot:$1; }
# win X1,Y1 X2,Y2 : two corners of a window
win() { d M:$1 e M:$2 e s:1; }
clr() { d k:'period period' k:1 M:266,64 e M:232,347 e M:592,347 e k:'period period'; }   # empty the construction area
m() { d k:1 M:$1 e; }                                                                    # open menu, press a button
new() { bash $W/s/fresh.sh; d k:70; }
keep() { d k:'period period' k:1 M:55,288 e s:1; d k:5 k:1 M:160,256 e M:52,348 e y:$1 k:Return s:1 k:Return s:3 k:'period period'; }   # from the construction area
