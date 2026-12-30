cd $HOME/work/cadpak-64
d(){ H=${H:-0.4} G=${G:-0.5} bash x/d.sh "$@"; }
st(){ d s:st; python3 -I x/st.py; }
waitmain(){ for i in $(seq 1 30); do [ "$(st)" = menu ] && { sleep 1; return; }; [ $((i%4)) = 0 ] && d k:F1; sleep 2; done; echo "NO MENU $1"; d s:err-$1; exit 1; }
sel(){ for k in "$@"; do d k:$k; done; sleep 4; }     # menu letters
new(){ waitmain new; sel c l; d k:y w:3 k:1 k:Return w:3 k:2 k:Return w:4 k:s w:3 k:Return w:3 k:Return w:6 k:Return w:3 k:Return w:8; waitmain new2; }
pt(){ d k:Tab w:4 k:a w:3 t:$1 k:Return w:${2:-5}; }   # absolute point, inches
save(){ waitmain $1; sel d i; d k:s w:3 t:$1 k:Return w:12; waitmain save-$1; }
shot(){ d s:$1; }
