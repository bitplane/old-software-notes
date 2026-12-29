# reopen.sh NAME... : (KLARTEXT.ZBS loaded in set C, CR_SET=2) loads each NAME.ZNG, takes a picture, writes NAME.TXT with KL_WRITE
G="bash $HOME/work/zpcad-atari/scripts/g.sh"
for n in "$@"; do
  $G 616,136 w:1 150,112 w:.5 468,120 w:3.5 k:Escape w:.5 t:$n k:Return w:3 s:re-$n "t:KL_WRITE(\"$n.TXT\")" k:Return w:5 | grep -v '^at'
  echo done $n
done
