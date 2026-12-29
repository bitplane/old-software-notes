# save.sh NAME 'CMD' 'CMD'... : empties the drawing, types the commands, saves as NAME.ZNG
G="bash $HOME/work/zpcad-atari/scripts/g.sh"
$G 't:ALLDELETE()' k:Return w:1 't:NORTHSEA()' k:Return w:1.5 k:Return w:1
n=$1; shift
for c in "$@"; do $G "t:$c" k:Return w:1; done
$G s:pre-$n 616,136 w:1.5 468,216 w:2 t:$n k:Return w:1.5 k:Return w:1.5 k:Return w:1.5 s:post-$n
