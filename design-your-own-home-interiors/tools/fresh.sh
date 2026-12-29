# fresh.sh : boot with run/p1.2mg and run/p2.2mg, start Interiors, pause
W=$HOME/work/dyoh-int; bash $W/scripts/up.sh $W/run/p1.2mg $W/run/p2.2mg
printf 'w 5\nstill 4 60\ndc 558 46\nstill 2 30\ndc 298 166\nw 75\nstill 4 60\ns fresh\n' > $W/tmp/fresh.st; bash $W/scripts/go2.sh $W/tmp/fresh.st
