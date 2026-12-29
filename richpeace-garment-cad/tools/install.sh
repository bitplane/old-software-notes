# in the box: make the Wine prefix and run the maker's installer in the sandbox
W=$HOME/work/richpeace-garment-cad
export WINEPREFIX=$W/wine WINEDEBUG=-all
setsid ${SHOP:?set SHOP to the workshop folder}/tools/sandbox --display 112 $W -- sh -c 'wineboot -i; wineserver -w; wine "unpack/ex/Richpeace_Garment_CAD_V8.0_(Free_Version)/setup.exe"; wineserver -w; echo finished' >$W/install.log 2>&1 </dev/null &
echo "install $!" >> $W/pids
