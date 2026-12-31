W=$HOME/work/flash-cad; d() { bash $W/s/drv.sh "$@" >/dev/null 2>&1; }
bash $W/s/fresh.sh
d k:70 k:1 M:55,192 e M:414,347 e k:Home e f:10,6 k:'period period' k:1 M:160,192 e k:Home e f:3,0 k:'period period' k:1 M:55,288 e s:1
d k:5 k:1 M:55,192 e M:590,347 e M:389,275 e y:1 k:Return s:1 y:0.7 k:Return s:1 k:period s:1 f:-4,-4 y:ROOM1 k:Return s:2 k:'period period'
d k:1 M:481,192 e M:112,347 e k:9 k:Home k:'Left Left Left Left Left Left Left Left Left Left Left Left Left Left Left Left Left Left Left Left Left Left Left Left Left Left ' k:'Down Down Down Down Down Down Down Down Down Down Down Down Down Down Down Down ' e k:Home k:'Right Right Right Right Right Right Right Right Right Right Right Right Right Right Right Right Right Right Right Right Right Right Right Right Right Right ' k:'Down Down Down Down Down Down Down Down Down Down Down Down Down Down Down Down ' e k:Home k:'Down Down Down Down Down Down Down Down Down Down Down Down Down Down Down Down Down Down Down Down Down Down ' e s:2 shot:r1 k:9 k:'period period'
d k:1 M:160,256 e M:52,348 e y:ROOM0003 k:Return s:1 y:plate k:Return s:3 k:'period period'
bash $W/s/fresh.sh
d k:5
for n in ROOM0003 ELLIPSE1 POLYGON1 CURVE001 DASHLN01 HATCH001 GRID0001 TEXTSZ01; do d k:1 M:55,256 e M:49,347 e y:$n k:Return s:2 k:'period period' k:67 s:2 shot:r_$n k:6 s:1; done
