view(55.5,734,75.4)
def newlayer(n): click(291,387); typ(n); key('Return',after=.35)
def edge(*ps):
    for a,b in ps: click(*px(a,b),after=.35)
def pickbox(a,b,c,d): drag(*px(a,b),*px(c,d))
def fresh(name=True):
    esc(2); menu('Edit',134); menu('File',75,after=.9); key('n',after=.9)
    menu('File',171,after=.7); click(116,449); click(227,500,after=.6); menu('View',125,after=.5)
def layers(): menu('Options',57,430,57,after=.7)
def current(i): click(150,147+12.5*i); click(371,318,after=.3); click(169,422,after=.5)
def setgrid(): menu('Options',74,430,91,after=.6); typ('0.25'); key('Tab'); typ('0.25'); key('Tab','Tab','Tab','space'); wait(.3); key('Return',after=.4); snap('grid')
def copybox(b,p,*qs):
    snap('none'); pickbox(*b); menu('Edit',271); snap('grid'); at(*p)
    for q in qs: at(*q,after=.4)
def solid(): menu('Options',57,430,125,620,142,after=.6); click(75,124); click(102,357,after=.4)
def wheel(a,b,s,first=False):
    at(a,b,after=.4); click(*px(a+1,b+.75),button=3,after=.6); typ(str(s)); key('Tab'); typ(str(s)); key('Return',after=.4)
    click(*px(a+1,b+.75),button=3,after=.6); key('Return',after=.5)
def custom(r,g,b):
    click(481,63,after=.6); click(180,373,after=.6)
    for y,v in ((331,r),(353,g),(376,b)): click(515,y,after=.1); key('End','BackSpace','BackSpace','BackSpace',after=.05); typ(str(v))
    wait(.2); shot('cc'); click(458,402,after=.4); click(109,318); shot('cd'); click(135,402,after=.4)
def brass(): click(481,63,after=.5); click(109,318); click(135,402,after=.3)
def saveas(name,sym=False):
    click(15,37,after=.3); move(35,143,.3); click(35,143,after=.8); typ(name)
    if sym: click(309,262,after=.5); click(309,294,after=.4)
    wait(.2); click(385,234,after=.9)
def openfile(n,s,folder='testdata'):
    menu('File',92,after=.9); click(250,234); typ('c'); key('colon'); typ('\\'+folder+'\\'+n); key('Return',after=1.3); shot(s)
def redefine(): menu('Modify',193,after=1); click(250,273); typ('c'); key('colon'); typ('\\arrow\\D_ARROW.SYM'); key('Return',after=1)
def saveto(folder,n): menu('File',143,after=.9); typ('c'); key('colon'); typ('\\'+folder+'\\'+n+'.gc1'); key('Return',after=1)
def dxfto(folder,n): menu('File',263,after=1); click(250,271); typ('c'); key('colon'); typ('\\'+folder+'\\'+n+'.dxf'); key('Return',after=1)
