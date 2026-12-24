exec(open(D+'/scenes/loco1.py').read())
def blue(a,b):
    o=subprocess.run(['import','-window','root','-crop','1x1+%d+%d'%(a,b),'-depth','8','rgb:-'],capture_output=True).stdout; return len(o)>2 and o[2]>200 and o[0]<90
def box():      # a message box in the middle: 'q' the question about saving, 'w' a warning
    wait(.5); return 'q' if blue(630,337) else 'w' if blue(560,338) else ''
def clear():
    for i in range(3):
        b=box()
        if not b: return
        key('n' if b=='q' else 'Return',after=.8)
def openone(n,view,folder='final'):
    menu('File',92,after=.9)
    if box()=='q': key('n',after=.9)
    click(250,234); typ('c'); key('colon'); typ('\\'+folder+'\\'+n); key('Return',after=1.2); clear(); shot('o-'+n.replace('.','-'))
    if view: menu('View',view,after=.7)
    clear(); move(985,640); wait(.3); shot('v-'+n.replace('.','-'))

def new():
    menu('File',75,after=1)
    for k in range(2):
        if box()=='q': key('n',after=1)
def dxfin(n):
    new(); menu('File',246,after=1); shot('i0-'+n); click(250,271 if not os.environ.get('Y') else int(os.environ['Y'])); typ('c'); key('colon'); typ('\\clean\\'+n+'.dxf'); key('Return',after=1.8); shot('i1-'+n); clear(); menu('View',125,after=.7); clear(); move(985,640); wait(.3); shot('i-'+n)
esc(2)
for n in os.environ.get('L','').split():
    if '.' in n: openone(n,0 if n=='settings.gc1' or n.endswith('.sym') else 125,'clean')
    else: dxfin(n)
