# batch.sh name... : fresh data disk, draw, extract, read, copy to testdata/fine
cd ~/work/input-cad-c64
c1541 -format "data,01" d64 data.d64 >/dev/null
timeout 580 python3 -B -I scripts/draw.py "$@"
F=$WORKSHOP/programs/input-cad-c64/new/testdata/fine
mkdir -p $F/pictures
for n in "$@"; do if [ -s out/$n.g ]; then cp out/$n.[glotikp] $F/; python3 -B -I scripts/rd.py $n | head -c 400; fi; done
