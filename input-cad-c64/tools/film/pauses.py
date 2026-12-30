import os,wave,array,glob,re
for f in sorted(glob.glob(os.path.expanduser('~/work/input-cad-c64/voice/*.wav'))):
    w=wave.open(f); r=w.getframerate(); a=array.array('h',w.readframes(w.getnframes())); n=r//50; q=[max(map(abs,a[i:i+n]))<350 for i in range(0,len(a),n)]
    o=[];c=0
    for i,x in enumerate(q):
        if x: c+=1
        else:
            if c>=8: o.append(round(i/50,1))
            c=0
    print(f[-6:-4],round(len(q)/50,1),o)
