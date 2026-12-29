cd "$HOME"/tmp/oc-try-terramodel/wineprefix/drive_c/tm2
for f in program/*.dll shared/*.dll; do wine regsvr32 /s "$f" && echo "OK $f"; done
wineserver -w
