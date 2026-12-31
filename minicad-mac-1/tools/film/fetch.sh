# fetch.sh : quit, shut the Mac down, copy the drawing and its exports into film/draw, stop everything
J=~/work/minicad-mac-1; cd $J
timeout 60 bash scripts/act.sh - menu:52,9,75,255 s:8 shot:q
timeout 60 bash scripts/shutdown.sh
mkdir -p film/draw; hmount emu/boot.dsk >/dev/null; hls -l ':MiniCAD'
hcopy -m ':MiniCAD:mill wheel' film/draw/millwheel.bin; hcopy -r ':MiniCAD:mill wheel' film/draw/millwheel.mcd
hcopy -r ':MiniCAD:wheel.txt' film/draw/millwheel-export.txt; hcopy -r ':MiniCAD:wheel.pict' film/draw/millwheel-export.pict
humount >/dev/null
bash scripts/stop.sh all
