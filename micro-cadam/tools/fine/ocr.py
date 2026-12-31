import glob
def font():
    a=bytes.fromhex('000010386cc6c6fec6c6c6c600000000')
    for p in glob.glob('/usr/share/**/vgabios-stdvga.bin',recursive=True)+glob.glob('/usr/share/seabios/*vga*.bin'):
        d=open(p,'rb').read(); i=d.find(a)
        if i>0: i-=65*16; return {d[i+c*16:i+c*16+16]:chr(c) for c in range(126,32,-1)}
    raise SystemExit('no font')
F=font()
def row(px,y,x0=0):
    s=''
    for x in range(x0,x0+633-x0,8):
        g=bytes(sum((1<<(7-i)) for i in range(8) if x+i<640 and sum(px[x+i,y+j])>60) for j in range(16))
        s+=F.get(g) or (' ' if not any(g) else '\x7f')
    return s
def lines(im,ylo=0,yhi=480):
    """[(y, text, colour)] of every row where most cells are letters"""
    px=im.load(); out=[]; y=ylo
    while y<=yhi-16:
        s=row(px,y); n=sum(c not in ' \x7f' for c in s); bad=s.count('\x7f')
        if n>=1 and n>=2*bad: out.append((y,s.rstrip().replace('\x7f','?'))); y+=14
        else: y+=1
    return out
if __name__=='__main__':
    import sys
    from PIL import Image
    for y,s in lines(Image.open(sys.argv[1]).convert('RGB')): print(y,repr(s))
