# seq.sh name... : load each, save back as name_r, one picture each
D=~/work/pagerender-3d/amiga/drive.py
for n in "$@"; do python3 $D 162 '@erase all' Return sleep:2 "@load Results:$n" Return sleep:3 "shot:$n" "@save work as Results:${n}_r" Return sleep:3; done
