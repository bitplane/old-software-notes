# one.sh NAME...   one drawing per fresh start (empty tables), so every file holds exactly what f_NAME draws.
# Run inside tools/box. NAME is 8 characters. The same start point every time (screen centre), relative F10.
S=$HOME/tmp/oc-${JOB:-try-flash-cad}/s
d() { bash $S/drv.sh "$@"; }
fresh() { d stop >/dev/null; rm -f "/home/user/tmp/oc-try-flash-cad/hd/FLASH!/MEMORY.TMP" "/home/user/tmp/oc-try-flash-cad/hd/FLASH!/TABLE1.TMP"; d start go s:2 k:Escape s:3; }
line() { d k:Home e f:$1 e k:period; }                        # from the centre by X,Y
poly() { d k:Home e; local p; for p in "$@"; do d f:$p e; done; d k:period; }
group() { d k:period k:1 M:55,288 e s:1; }                    # ALLVECTORS
save() { group; d k:5 k:1 M:160,256 e M:52,348 e y:$1 k:Return s:1 k:Return s:2 k:67 s:3 shot:o_$1; }
. $S/set1.sh
for n in "$@"; do fresh; d shot:e_$n; f_$n; echo done $n $(date +%T); done
d stop
