set -e
cd $HOME/work/mac-two
python3 -I scripts/ad2bin.py unpack/md bin/md
hmount emu/mc1.dsk >/dev/null
for f in 'MiniCad+1.0' 'MiniCad Startup' 'Minicad+ Tutorial' 'READ ME'; do hcopy -m ":$f" "bin/mc/$f.bin"; done
hcopy -t ':READ ME' emu/mc_readme.txt
humount
hmount emu/mc3.dsk >/dev/null
for f in 'cm-.00-1x1' 'inches-.000-1x1' 'mm-.00-1x.5' 'Meters-.000-1x250' 'Fract-1/16-1x48' 'Elect-.000-Sym'; do n=$(echo "$f" | tr / -); hcopy -m ":Startup Files:Startup Files:$f" "bin/mc/$n.bin"; done
humount
cp dl/System753.dsk emu/boot.dsk
hmount emu/boot.dsk >/dev/null
python3 -I scripts/tohfs.py bin/md ':MacDraft'
python3 -I scripts/tohfs.py bin/mc ':MiniCAD'
hls -l ':MacDraft' ':MiniCAD'
hdir | head -5
humount
cat > emu/prefs <<P
disk $HOME/work/mac-two/emu/boot.dsk
rom $HOME/work/mac-two/dl/Quadra-650.rom
extfs $HOME/work/mac-two/xfer
screen win/640/480
ramsize 8388608
modelid 14
displaycolordepth 1
cpu 4
fpu true
nosound true
nocdrom true
nogui true
jit false
ignoresegv true
P
