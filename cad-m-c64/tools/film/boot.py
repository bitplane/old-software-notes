import sys,time,os; sys.path.insert(0,'scripts')
from bm import *; from PIL import Image
b=Bm(); pal=eval(open('pal.txt').read())
def png(f):
    im=b.shot(); I=Image.fromarray(im.copy(),'P'); I.putpalette(sum(map(list,pal[:16]),[])); I.save('shots/'+f+'.png'); print(f,time.time()-t,flush=True)
def go(): s=b; s.cmd(0xaa)
t=time.time(); go(); time.sleep(4)
f=(os.getcwd()+'/prog.d64:cad boot').encode(); b.cmd(0xdd,struct.pack('<BHB',1,0,len(f))+f); go()
for k in range(12):
    time.sleep(6); png('b%d'%k); m=b.mem(0x400,0x7e7); go()
    if bytes([12,15,1,4,32,3,1,4,45,13]) in bytes(x&127 for x in m): print('title'); break
time.sleep(3); b.keys(b'1'); go()
for k in range(6):
    time.sleep(8); png('c%d'%k); b.save(os.getcwd()+'/main%d.vsf'%k); print('pc',b.cmd(0x31,b'\0').hex(),b.mem(0x314,0x319).hex()); go()
