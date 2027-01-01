# after a restart: open every file of testdata/fine again in A9CAD, check the name in the title bar (OCR), picture.
# python3 -B reopen.py EXT NAME...   EXT = dwg (pictures kept) or dxf (pictures only compared)
import sys,os,subprocess,re
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from drv import *
ext_=sys.argv[1]; out=W+'/shots/re_'+ext_; os.makedirs(out,exist_ok=True)
norm=lambda s: re.sub('[^a-z0-9]','',s.lower()).replace('l','1').replace('i','1').replace('o','0')
stop(); start(wait=10)
w(1)  # keep the blank first drawing open: closing all moves the menus
for n in sys.argv[2:]:
    ok=False
    for attempt in (1,2):
        k('Escape'); c(32,38,0.5); c(62,81,1.2); ty('C:\\d\\%s.%s'%(n,ext_),0.3); k('Return',t=2)
        shot(out+'/title.png','420x24+0+0')
        subprocess.run(['convert',out+'/title.png','-resize','300%','-colorspace','Gray','-negate',out+'/title2.png'],check=True)
        t=subprocess.run(['tesseract',out+'/title2.png','-','--psm','7'],capture_output=True,text=True).stdout.strip()
        ok=norm('%s.%s'%(n,ext_)) in norm(t)
        if ok: break
    ext(); m(900,700); w(0.6); shot(out+'/%s.png'%n,'739x572+52+79')
    print(n,ext_,'OK' if ok else 'TITLE?',t,flush=True)
    close(); k('n',t=0.4)
stop()
