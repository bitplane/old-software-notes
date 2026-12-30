# the guide's first drawing from a fresh start on a clean data disk, save, restart, reopen
cd ${W:-$HOME/work/home-designer-c128}; . scripts/lib.sh
c1541 -format "data,01" d64 disks/first.d64 >/dev/null
boot disks/work.d64 disks/first.d64
v 'new' 3; v 'ins lin' 2; pt 40 40; pt 140 40; pt 40 130; pt 140 100 2; ret; v 'ins box' 2; pt 160 40; pt 220 90 2; ret; v 'rep' 5; shot y1; v 'fil first' 6; v 'sta' 3; shot y2
mon 'detach 9'; c1541 disks/first.d64 -list | grep -v OPEN
boot disks/work.d64 disks/first.d64
v 'new' 3; v 'loa first' 8; shot y3; v 'sta' 3; shot y4; sm y1 y2 y3 y4
