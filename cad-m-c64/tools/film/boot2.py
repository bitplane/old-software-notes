import sys,time,os; sys.path.insert(0,'scripts')
from bm import *; from PIL import Image
b=Bm(); pal=eval(open('pal.txt').read())
def png(f):
    im=b.shot(); I=Image.fromarray(im.copy(),'P'); I.putpalette(sum(map(list,pal[:16]),[])); I.save('shots/'+f+'.png'); print(f,time.time()-t,flush=True)
t=time.time(); b.load(os.getcwd()+'/main2.vsf'); b.cmd(0xaa)
for k in range(12):
    time.sleep(7); print(b.cmd(0x31,b'\0').hex()[6:16],b.mem(0xd011,0xd018).hex(),flush=True)
    if b.mem(0xd011,0xd011)[0]&0x20: b.cmd(0xaa); time.sleep(5); png('d'); b.save(os.getcwd()+'/main.vsf'); print('main'); break
    b.save(os.getcwd()+'/mainx.vsf'); b.cmd(0xaa)
png('d')
