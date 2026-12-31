W=$HOME/work/flash-cad
bash $W/s/drv.sh stop >/dev/null 2>&1
rm -f "$W/hd/FLASH!/MEMORY.TMP" "$W/hd/FLASH!/TABLE1.TMP"
bash $W/s/drv.sh start go s:2 k:Escape s:3 >/dev/null
