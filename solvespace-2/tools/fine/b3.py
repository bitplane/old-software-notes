import sys; sys.path.insert(0,__file__.rsplit('/',1)[0])
from drv import *
def styled():
    rect((-20,-10),(20,10))
    for p in ((10,10),(10,-10),(-20,5),(20,5)): pt(*p)
    newstyle(10,10); w(1.2)
def change(x,y,val): click(x,y,after=.8); typ(val); key('Return',after=1)
def st(*acts):
    styled()
    for a in acts:
        if len(a)==3: change(*a)
        else: click(*a,after=.8)
def comment(text=None,at=(0,10)):
    key('semicolon'); pt(*at,b=1); w(.8); esc()
    if text is not None:
        dbl(*S(*at)); key('ctrl+a'); key('Delete'); 
        if text: typ(text)
        key('Return',after=.8); esc()
def cstyle(*acts):
    comment('Style test'); pt(0,10); newstyle(0,10); w(1.2)
    for a in acts:
        if len(a)==3: change(*a)
        else: click(*a,after=.8)
items=[
 ('style-base',lambda:st()),
 ('style-red',lambda:st((1120,161,'1, 0, 0'))),
 ('style-width-6px',lambda:st((967,181,'6'))),
 ('style-width-2mm',lambda:st((1044,201),(967,181,'2'))),
 ('style-filled',lambda:st((838,282))),
 ('style-filled-blue',lambda:st((838,282),(1120,261,'0, 0, 1'))),
 ('style-hidden',lambda:st((829,501))),
 ('style-noexport',lambda:st((829,521))),
 ('style-renamed',lambda:(st((1102,111)),typ('outline'),key('Return'))),
 ('comment-base',lambda:cstyle()),
 ('comment-height-30',lambda:cstyle((985,341,'30'))),
 ('comment-angle-30',lambda:cstyle((967,381,'30'))),
 ('comment-left-bottom',lambda:cstyle((838,441),(838,461))),
 ('comment-right-top',lambda:cstyle((1017,441),(1017,461))),
 ('comment-red',lambda:cstyle((1120,161,'1, 0, 0'))),
 ('comment-accents',lambda:comment('Café Ångström Øre ß µ ±°')),
 ('comment-long',lambda:comment('A long comment: '+'0123456789 '*14+'end')),
 ('comment-default',lambda:comment()),
]
run(items); sheet([n for n,f in items],'s6')
