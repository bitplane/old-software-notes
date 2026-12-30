"""reads the X, Y readout on First CADD's top line (8 pixel cells)"""
import os,pickle
from PIL import Image
H=os.path.dirname(os.path.abspath(__file__))
def cells(im):
    im=im.convert('L').crop((0,0,536,17)); return [bytes(1 if p<128 else 0 for p in im.crop((i*8,0,i*8+8,17)).getdata()) for i in range(67)]
def learn(shots):
    g={}
    for path,x,y in shots:
        c=cells(Image.open(path)); used=[b for b in c[:24] if any(b)]
        s='X'+x+'Y'+y
        assert len(used)==len(s),(path,len(used),s)
        for ch,b in zip(s,used): g[b]=ch
    pickle.dump(g,open(H+'/glyphs.pkl','wb'))
_g=None
def read(im):
    global _g
    if _g is None: _g=pickle.load(open(H+'/glyphs.pkl','rb'))
    s=''.join(' ' if not any(b) else _g.get(b,'8') for b in cells(im)[:24])
    p=s.split()
    try:
        assert p[0]=='X' and p[2]=='Y'
        return float(p[1]),float(p[3])
    except Exception: return None
