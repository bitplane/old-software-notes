import sys,time,math,os,signal,re,subprocess
sys.path.insert(0,os.path.expanduser('~/work/t-square/tools'))
from tsq import *
def awake(on):
    for p in filter(str.isdigit,os.listdir('/proc')):
        try:
            c=open(f'/proc/{p}/cmdline','rb').read().split(b'\0')
            if os.path.basename(c[0]).startswith(b'dosbox') and b'oc-data-t-square' in b' '.join(c): os.kill(int(p),signal.SIGCONT if on else signal.SIGSTOP)
        except (OSError,IndexError): pass
    time.sleep(.2)
def shot(n,box=None): im=grab(); (im.crop(box) if box else im).save(f'{D}/shots/{n}.png')
