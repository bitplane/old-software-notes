d() { bash $W/scripts/d.sh "$@"; }
mv_() { bash $W/scripts/mv.sh "$@"; }
square() { d k:o s:2 k:s s:0.5; mv_ 8 $1; d k:l s:0.8; mv_ 7 $1; d k:l s:0.8; mv_ 5 $1; d k:l s:0.8 k:e s:2; }
