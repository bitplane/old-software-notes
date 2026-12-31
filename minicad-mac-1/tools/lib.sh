J=~/work/minicad-mac-1
W_=${W_:-${OLDCAD_DATA:-..}}
export DISPLAY=:395
tree() { local c; for c in $(ps -o pid= --ppid $1); do tree $c; done; echo $1; }
ours() { local P=$(cat $J/emu/b2.pid 2>/dev/null); [ -n "$P" ] || return; { tree $P; ps -eo pid,sess | awk -v s=$P '$2==s{print $1}'; } | sort -u; }
pause() { for p in $(ours); do kill -STOP $p 2>/dev/null; done; }
resume() { for p in $(ours); do kill -CONT $p 2>/dev/null; done; }
geom() { local g; g=$(xwininfo -root -tree | awk '/"Basilisk II"/{print $NF}' | tail -1); OX=$(echo $g | cut -d+ -f2); OY=$(echo $g | cut -d+ -f3); OX=${OX:-191}; OY=${OY:-133}; }
grab() { geom; import -window root $J/shots/full.png; convert $J/shots/full.png -crop 640x480+$OX+$OY +repage $J/shots/$1.png; }
