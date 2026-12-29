# boot, open disk 1, start Interiors, leave paused ; usage: go.sh  (uses run/d1.2mg run/d2.2mg)
W=${W:-$HOME/work/dyoh-int}
bash $W/scripts/boot.sh $W/run/d1.2mg $W/run/${D2:-test.2mg}
bash $W/scripts/d.sh "dc 590 92" "w 14" "dc 330 228" "fast" "w 30" "slow" "w 2" "s start"
