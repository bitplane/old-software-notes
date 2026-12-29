# new prefix and InstallShield 3 setup from the unpacked files in $J/inst$V
. "$(dirname "$0")/env.sh"
export DISPLAY=:$D
cd $SHOP
setsid tools/sandbox --display $D $J -- bash -c 'wineboot -i; wineserver -w; cd $HOME/../inst'$V' && wine setup.exe; wineserver -w' >$J/setup$V.log 2>&1 &
echo $! > $J/setup.pid
sleep ${1:-40}
import -window root $J/a.png
