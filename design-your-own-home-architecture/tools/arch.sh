# boot GS/OS (Interiors disk 1) with an Architecture disk 1 copy and start ARCHITECTURE ; usage: arch.sh [ARCHDISK]
W=${W:-$HOME/work/apple2}; D="python3 -I $W/scripts/drive.py"
bash $W/scripts/boot.sh $W/run/boot.2mg "${1:-$W/run/arch1.2mg}"
$D "dc 590 172" "w 8" "s finder"
$D "dc 118 165" "fast" "w 30" "slow" "w 3" "s a"
