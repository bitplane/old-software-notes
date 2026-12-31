# verify.sh NAME...   one fresh start, then LOAD FILES > NEW each drawing and shoot the overview (F1) as r_NAME.
S=$HOME/tmp/oc-${JOB:-try-flash-cad}/s
. <(sed -n '/^d() /,/^fresh() /p' $S/one.sh)
fresh; d k:5
for n in "$@"; do d k:1 M:55,256 e M:52,348 e y:$n k:Return s:3 shot:m_$n k:67 s:3 shot:r_$n k:6 s:1; done
if [ -n "$DXF" ]; then d k:1 M:55,256 e M:292,348 e y:$DXF k:Return s:4 shot:x_load k:67 s:3 shot:x_over k:6; fi
d stop
