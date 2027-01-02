"""make.py NAME... : makes the named drawings (new drawing, steps, every format, picture, close)."""
from mx import *
D={}
def d(name,layer):
    def deco(f): D[name]=(layer,f,{}); return f
    return deco
def line(x1,y1,x2,y2): cmd('l1',.4); pt(x1,y1); pt(x2,y2); time.sleep(.3)
@d('base-line','pair')
def _(): line(20,-30,90,-30)
@d('line-colour','pair')
def _(): cmd('c3'); line(20,-30,90,-30)
@d('line-dash','pair')
def _(): cmd('m4'); line(20,-30,90,-30)
@d('line-width','pair')
def _(): cmd('d4'); line(20,-30,90,-30)
@d('numbers-negative','pair')
def _(): line(-40,25,-5.5,-12.25)
@d('numbers-large','pair')
def _(): line(-100000,30000,250000.5,-75000.25)
@d('numbers-fine','pair')
def _(): line(20.001,-30.002,20.0254,-30.5005); line(33.3333,-40,66.6667,-40)
exec(open(os.path.dirname(os.path.abspath(__file__))+'/more.py').read()) if os.path.exists(os.path.dirname(os.path.abspath(__file__))+'/more.py') else None
def new50(n):
    dl('ne','Neue Zeichnung'); field(*lab('Name',90),n); field(361,86,'50'); button('OK'); finish('Neue Zeichnung'); time.sleep(.3)
for name in sys.argv[1:]:
    layer,f,_k=D[name]
    try:
        pens(); (new50 if name=='scale-1-50' else new)(layer); f(); out(name); close()
    except BaseException as e:
        print('FAIL',name,str(e)[:200],flush=True); shot('fail-'+name)
        try:
            for i in range(2):
                if 'Ja' in txt(): button('Ja',wait=1.0)
                elif seen('Abbruch'): button('Abbruch',exact=False,wait=1.0)
            key('Return'); click(566,99,wait=1.0); pens(); 
            if title(): close()
        except BaseException as e2: print('recover failed',str(e2)[:100]); raise
        if seen('Workbench'): print('recover failed: program gone'); raise
