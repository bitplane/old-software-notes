# take.sh : (outside the box) blank data disk, fresh start, whole film in one take ; result take/film.mkv, film/take.log
W=~/work/dyoh-int; cd $W; B=~/oldcad-data/tools/box
$B timeout 60 bash $W/scripts/down.sh; cp run/film2.2mg run/p2.2mg; cp disks/disk1.2mg run/p1.2mg
$B timeout 280 bash $W/scripts/fresh.sh
$B timeout 580 bash $W/scripts/go2.sh $W/film/film.st; cp cfg/auto.log film/take.log
grep -E "ERR|STUCK|over|LATE|gave" film/take.log; tail -1 film/take.log; ffprobe -v error -show_entries format=duration -of csv take/film.mkv
