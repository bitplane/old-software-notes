# build.sh : boot disk = System753.dsk + :MiniCAD (program from disk 2, the clean copy; files from disks 1,3,4,5)
set -e
cd $HOME/work/minicad-mac-1
rm -rf bin/mc; mkdir -p bin/mc
get() { hmount emu/$1.dsk >/dev/null; hcopy -m "$2" "bin/mc/$3.bin"; humount >/dev/null; }
get mc2 ':MiniCad+1.0' 'MiniCad+1.0'
get mc1 ':MiniCad Startup' 'MiniCad Startup'
get mc1 ':Minicad+ Tutorial' 'Minicad+ Tutorial'
for f in 'cm-.00-1x1' 'inches-.000-1x1' 'mm-.00-1x.5' 'Meters-.000-1x250' 'Fract-1/16-1x48' 'Elect-.000-Sym'; do get mc3 ":Startup Files:Startup Files:$f" "$(echo "$f" | tr / -)"; done
for f in A B E; do get mc4 ":Sample Files:Sample $f" "Sample $f"; done
get mc5 ':Misc*:MiscToolsA.Symb' MiscToolsA.Symb
cp dl/System753.dsk emu/boot.dsk
hmount emu/boot.dsk >/dev/null
python3 -I scripts/tohfs.py bin/mc ':MiniCAD'
hls -l ':MiniCAD'
humount
cat > emu/prefs <<P
disk $HOME/work/minicad-mac-1/emu/boot.dsk
rom $HOME/work/minicad-mac-1/dl/Quadra-650.rom
extfs $HOME/work/minicad-mac-1/xfer
screen win/640/480
ramsize 16777216
modelid 14
displaycolordepth 8
cpu 4
fpu true
nosound true
nocdrom true
nogui true
jit false
ignoresegv true
P
