set -e
cd "${WORK:?}/out"
hmount ../emu/boot.dsk >/dev/null
hcopy -m ':MacDraft:parade wagon' parade-wagon.bin
hcopy -r ':MacDraft:parade wagon' parade-wagon.mdft
hcopy -m ':MacDraft:wagon pict' parade-wagon-pict.bin
hcopy -r ':MacDraft:wagon pict' parade-wagon-pict.pict
hls -l ':MacDraft'
humount
