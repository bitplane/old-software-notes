# usage: python3 -I help2txt.py Help.HLP   (writes help.txt: the built-in help as text)
import struct,re
b=open(__import__('sys').argv[1],'rb').read()
# offset table then text
i=0; offs=[]
while True:
    v=struct.unpack('>I',b[i*4:i*4+4])[0]
    if v>len(b): break
    offs.append(v); i+=1
print('table entries',len(offs),'ends at',i*4, 'distinct', len(set(offs)))
open('help.txt','w').write(b[i*4:].decode('latin-1').replace('\x00','\n@@\n'))
