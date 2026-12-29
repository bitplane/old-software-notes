# run the 5.1 demo's own DXF converter by hand, with its path quoted
. "$(dirname "$0")/env.sh"; export WINEPREFIX=$J/p97; cd $SHOP
tools/sandbox $J -- bash -c 'cd "$WINEPREFIX/drive_c/VariCAD/vykresy" && for f in *.dxf; do timeout 30 wine "C:\\Program Files (x86)\\VariCAD\\bin\\dxfin.exe" -o "${f%.dxf}.dwb" -s "$f" >>$WINEPREFIX/../dxfin97.log 2>&1; done; wineserver -w'
