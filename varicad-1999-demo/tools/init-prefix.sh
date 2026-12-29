. "$(dirname "$0")/env.sh"
export WINEDEBUG=-all
cd $SHOP && tools/sandbox --display $D $J -- bash -c 'wineboot -i; wineserver -w'
