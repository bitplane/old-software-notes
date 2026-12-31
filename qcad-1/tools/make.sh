# helpers for the fine test drawings (source it, then: $d new "$BASE"; edit 17 93; ...; sv name.dxf). Drawings go to /draw/fine.
export W=~/work/qcad-1-data; d="bash $W/d.sh"
sv() { $d back back back "save /draw/fine/$1" "shot s_${1%.*}" close; }
BASE='line 10 10 60 10'
# edit X Y: edit tool at X Y, select all, proceed, X/Y input
ED() { echo "click 49 220|sleep .3|click $1 $2|sleep .4|click 49 93|sleep .4|click 32 283|sleep .6|click 49 220|sleep .4"; }
edit() { local a; IFS="|" read -ra a <<<"$(ED $1 $2)"; $d "${a[@]}"; }
