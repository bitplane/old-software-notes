# boot.sh : (re)start INPUT-CAD V4/1 from work.d64 and wait for the main menu
cd $HOME/work/input-cad-c64; bash scripts/drive.sh quit 2>/dev/null
bash scripts/start.sh 'work.d64:cad v4/*'; sleep 5; bash scripts/drive.sh warp w:45 warp w:2 warp w:45 warp w:4 nowarp
