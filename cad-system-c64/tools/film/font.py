"""writes the 14 letters as figure files for the program's f and t commands (load address $9E00, x,y of every dot, FF FF, CR)"""
import os
W=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F={'a':'1c 3e 63 63 7f 7f 63 63 63','b':'7e 7f 63 63 7e 63 63 7f 7e','e':'7f 7f 60 60 7e 60 60 7f 7f','f':'7f 7f 60 60 7e 7e 60 60 60',
'g':'3e 7f 60 60 6f 63 63 7f 3e','h':'63 63 63 63 7f 7f 63 63 63','i':'78 78 30 30 30 30 30 78 78','l':'60 60 60 60 60 60 60 7f 7f',
'n':'63 73 73 7b 6b 6f 67 67 63','r':'7e 7f 63 63 7e 78 6c 66 63','s':'3e 7f 60 60 3e 03 03 7f 3e','t':'7e 7e 18 18 18 18 18 18 18',
'u':'63 63 63 63 63 63 63 7f 3e','w':'63 63 63 63 6b 6b 7f 77 63'}
os.makedirs(W+'/fig',exist_ok=True)
for ch,h in F.items():
    b=b'\x00\x9e'
    for y,r in enumerate(h.split()):
        for x in range(7):
            if int(r,16)>>(6-x)&1: b+=bytes([x,y])
    open(W+'/fig/%s.prg'%ch,'wb').write(b+b'\xff\xff\r')
