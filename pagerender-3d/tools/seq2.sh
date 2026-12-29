# seq2.sh "out|base|cmd|cmd..." ... : load base, run the commands, shot, save work as out
D=~/work/pagerender-3d/amiga/drive.py
for item in "$@"; do
  IFS='|' read -r -a a <<<"$item"; o=${a[0]}
  python3 $D 162 '@erase all' Return sleep:1
  [ -n "${a[1]}" ] && python3 $D 162 "@load Results:${a[1]}" Return sleep:2
  for c in "${a[@]:2}"; do python3 $D 162 "@$c" Return sleep:2.5; done
  python3 $D 162 "shot:$o" "@save work as Results:$o" Return sleep:3
done
