# answer the set-up questions, one key at a time
export SHOP=~/oldcad-data; . $HOME/work/autosketch-acorn/tools/lib2.sh
resume; export HOLD=0.22; for n in "$@"; do a t:$n w:1.5 k:Return w:4; done; sleep 3; p2 q; pz
