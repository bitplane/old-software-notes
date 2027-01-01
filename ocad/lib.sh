W=~/work/ocad; cd $W; export PATH=$W/s:$PATH DISPLAY=:535
tree() { local p=$1 c; echo $p; for c in $(ps -o pid= --ppid $p); do tree $c; done; }
wake() { [ -f sb.pid ] && kill -CONT $(tree $(cat sb.pid)) 2>/dev/null; true; }
nap() { [ -f sb.pid ] && kill -STOP $(tree $(cat sb.pid)) 2>/dev/null; true; }
shot() { import -window root -crop ${2:-1026x792+0+0} +repage +dither -colors 200 PNG8:shots/$1.png; }
