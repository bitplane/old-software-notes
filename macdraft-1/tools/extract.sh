cd $HOME/work/mac-two
N=~/oldcad-data/programs/macdraft-1/new/testdata
cp emu/boot.dsk emu/copy.dsk; hmount emu/copy.dsk >/dev/null
for f in arc arrow circd circr dashed group line oval poly free ortho rect rectgray rectround rectthick rotated size text quarter pictout linebox; do
 hcopy -r ":MacDraft:$f" $N/$f.mdft; hcopy -m ":MacDraft:$f" $N/$f.bin; done
mv $N/pictout.mdft $N/pictout.pict
hls -l :MacDraft; humount
python3 -I - <<'P'
import glob,os
N='~/oldcad-data/programs/macdraft-1/new/testdata'
for p in sorted(glob.glob(N+'/*.mdft')):
    d=open(p,'rb').read(); print(os.path.basename(p),len(d))
for n in ('line','rect','pictout'):
    p=N+'/'+n+('.pict' if n=='pictout' else '.mdft'); d=open(p,'rb').read()
    print(n,len(d))
    for i in range(0,min(len(d),800),32):
        c=d[i:i+32]
        if any(c): print('%04x'%i,c.hex(' ',2))
P
