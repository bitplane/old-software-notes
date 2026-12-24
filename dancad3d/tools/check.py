import sys; sys.path.insert(0,'.'); from dcread import read
import glob,os
for n in 'EMPTY LINES CURVES STYLES ELEMS TEXT SOLIDS COPIES VIEWS TRY1'.split():
    q=read(f'got/3D/{n}.3D')[1]; r=read(f"got/3D/{n[:5] if n!='TRY1' else 'TRY1OLD'}{'R' if n!='TRY1' else ''}.3D")[1]; a=read(f'got/ASCII/{n}.ASC')[1]
    d=lambda A,B:max([abs(x-y) for (p,_),(s,_) in zip(A,B) for x,y in zip(p,s)] or [0])
    at=lambda A,B:all(x[1][:4]==y[1][:4] for x,y in zip(A,B))
    e=[l for f in sorted(glob.glob(f'got/3D/{(n+"0000")[:5]}0*.3DE')) for l in read(f)[1]] if 0 else sum([read(f)[1] for f in sorted(glob.glob(f"got/3D/{(n+'0')[:5] if n!='TRY1' else 'TRY10'}[0-9][0-9][0-9].3DE"))],[])
    print(n,len(q),len(r),len(a),len(e),'max diff',d(q,r),d(q,a),d(q,e) if e else '-',at(q,r),at(q,a), {x[1][4:] for x in r})
