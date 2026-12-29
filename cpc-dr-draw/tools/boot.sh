# boot.sh DATA.dsk
W=$HOME/work/cpc-dr-draw/w2; cd $W; . s/h.sh
[ -f cap32.pid ] && kill $(cat cap32.pid) 2>/dev/null; sleep 1
rm -f /tmp/.X11-unix/X169.none
bash $W/kit/cpc-start.sh try-cpc-dr-draw/w2 169 run/boot.dsk run/${1:-work.dsk} $2; sleep 4; cpc_focus
line '|cpm' 20; line 'put printer file a:plot.prn' 9; line 'b:' 4; line 'a:draw' 60
s boot
