cd $HOME/work/cadpak-64
[ -f draw.d64 ] || c1541 -format "draw,01" d64 draw.d64 >/dev/null
[ -f vice.pid ] && kill $(cat vice.pid) 2>/dev/null; sleep 1
bash x/c64.sh s1.g64 kbcadpak-64; sleep 28
d(){ bash x/d.sh "$@"; }
d k:3 k:Return w:3 warp w:10 warp w:4 k:s w:4 k:Return w:5 k:Return w:8 k:Return w:8 k:Return w:14 s:menu
for i in 1 2 3; do d s:st; [ "$(python3 -I x/st.py)" = menu ] && break; d k:Return w:10; done
