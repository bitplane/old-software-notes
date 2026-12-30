W=~/work/inquire-design; S=$OLDCAD/tools/box
$S bash $W/tools/session.sh stop 2>/dev/null; sleep 6
# the unit is kept from the last run: put it back, and clear the last run's saved drawing
sed -i 's/^"UnitOfMeasurement"=.*/"UnitOfMeasurement"="METERS"/' ~/work/inquire-design/wineprefix/user.reg
rm -rf ~/work/inquire-design/wineprefix/drive_c/GATE/.Knob ~/work/inquire-design/wineprefix/drive_c/GATE/Knob.ipf
$S timeout 60 bash $W/tools/session.sh start; sleep 2; $S timeout 20 bash $W/tools/session.sh app; sleep ${1:-22}
