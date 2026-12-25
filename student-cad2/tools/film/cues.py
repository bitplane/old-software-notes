# the cues of every line; read by plan2.py. S(...) is a still
def S(ph,t,v,least=.1): return (ph,t,t,v,least)
ME=lambda s,w,n=0: A(s,w,n,True,-.7)                       # the moment a menu has closed again
D=lambda s,n,**k: A(s,'d:',n,True,**k)                     # the n-th double click of a step: a tool, or the end of a shape
MS,MD,TB,MM,MD2,MZ,ZF=V(5,120,0),V(5,120,90),V(5,135,100),V(5,60,0),V(5,150,0),V(5,230,0),V(5,140,100)
C=dict(
a1=[('Sixty','*',0,F,0)],
a2=[S('This is',E('open')-.1,F),S('The menus',E('open')-.1,V(5,0,0)),('The screen','*',0,V(5,100,110),0)],
b1=[S("You can't",E('open')-.1,F),('Everything',B('grid'),ME('grid','i:S'),MS,1.5),('Make it',ME('grid','i:S'),A('grid','k:Return')-.1,MD,1.5),S('A person',A('grid','k:Return')-.1,MD),S("and that's",E('grid')-.05,F)],
c1=[('Double',B('stools'),A('stools','l:'),F,1.5),('A small',A('stools','l:'),A('stools','k:Return'),TB,1.5),('Eight',A('stools','k:Return'),E('stools'),F,5)],
c2=[('Then the',B('round table'),E('round table'),F,4),('Mark it',B('round macro'),A('round macro','i:M'),F,2),('and pick',A('round macro','i:M'),ME('round macro','i:M'),MM,1.5),('That makes',ME('round macro','i:M'),E('round macro'),F,2)],
c3=[('Zoom out',B('zoom out'),E('to its place'),F,5),('Kopieren',A('two more','i:E'),ME('two more','i:E'),MD2,1.5),('but it',ME('two more','i:E'),A('two more','c:',1),F,1.5),('So click',A('two more','c:',1),A('two more','c:',2),F,1.5),('then click',A('two more','c:',2),A('two more','down'),F,1.5),('and drag',A('two more','down'),A('two more','i:E',1),F,1.5),(None,A('two more','i:E',1),E('two more'),F,5)],
c4=[('Three',B('second row'),A('second row','i:E'),F,5),('One more',A('second row','i:E'),E('second row'),F,5)],
d1=[('Now the',B('walls'),E('walls'),F,5)],
d2=[('On the left',B('kitchen'),D('kitchen',5),F,5),S('The gap',D('kitchen',5),F),('and the thin',D('kitchen',5),D('kitchen',7,d=.6),F,5),S('so the',D('kitchen',7,d=.6),F),('Then it',D('kitchen',7,d=.6),E('kitchen'),F,5)],
d3=[('The food',B('food'),D('food',1,d=.6),F,5),S('The checks',D('food',1,d=.6),F),('In front',D('food',1,d=.6),E('food'),F,5)],
d4=[('Each door',B('doors'),D('doors',5,d=.6),F,5),S('and they',D('doors',5,d=.6),F),('Letters',D('doors',5,d=.6),E('doors'),F,5)],
e1=[('Six tables',B('count'),E('count'),F,5),S("That's twelve",E('count'),F),S('A fourth',E('count'),F)],
e2=[S('Ten to',E('count'),F),S("And there's",E('count'),V(6,196,50))],
f1=[S("So I'll",E('count'),F),("There's no",B('save rounds'),E('save rounds'),F,1.5),S('When you',E('save rounds'),F),('Then mark',B('delete'),A('delete','i:E'),F,2.5),('and L',A('delete','i:E'),ME('delete','i:E'),MD2,1.5),(None,ME('delete','i:E'),E('delete'),F,2.5)],
g1=[('To get',B('go close'),ME('go close','i:Z',0),MZ,2),('choose the',ME('go close','i:Z',0),A('go close','k:Return'),ZF,2),('Seite',A('go close','i:Z',1),ME('go close','i:Z',1),MZ,1.5),('Then take',A('go close','i:Z',2),ME('go close','i:Z',2),MZ,1.5),('and click',ME('go close','i:Z',2),E('go close'),F,2)],
g2=[('A chair',B('fine grid'),A('fine grid','k:Return')-.1,MD,1.5),S("Don't use",A('fine grid','k:Return')-.1,MD),S('One step',E('fine grid')-.05,F)],
g3=[('A black',B('one chair'),D('one chair',1,d=.5),F,5),('and a box',D('one chair',1,d=.5),D('one chair',3,d=.5),F,5),('Make those',D('one chair',3,d=.5),E('one chair'),F,4)],
g4=[('Copy it',B('two'),A('two','down'),F,4),('and drag',A('two','down'),A('two','up')-.1,F,1.5),S('The line',A('two','up')-.1,V(5,256,20)),('Two chairs',A('two','up')-.1,E('two'),F,4),('Copy that',B('four'),E('four'),F,4)],
g5=[('Four more',B('eight'),A('eight','i:E',1),F,4),('and Sp',A('eight','i:E',1),ME('eight','i:E',1),MD2,1.5),(None,ME('eight','i:E',1),E('eight'),F,2.5)],
g6=[('The table',B('table'),D('table',1,d=.6),F,5),('With the',D('table',1,d=.6),E('table'),F,4)],
h1=[('Back out',B('zoom out 2'),E('zoom out 2'),F,5),('From here',B('sixteen'),A('sixteen','i:M'),F,4),S('Sixteen',A('sixteen','i:M')-.1,F,1.6),(None,A('sixteen','i:M'),E('sixteen'),F,4)],
h2=[(None,B('thirty-two'),A('thirty-two','i:M'),F,4),S('Thirty',A('thirty-two','i:M')-.1,F,1.6),(None,A('thirty-two','i:M'),E('thirty-two'),F,4)],
h3=[(None,B('sixty-four'),E('sixty-four'),F,4),S('Sixty',E('sixty-four'),F,1.6),("That's eight",B('new count'),E('new count'),F,3),S('and four',E('new count'),F)],
i1=[('The dots',B('clear way'),E('clear way'),F,5),S('No chair',E('clear way')+.35,F),S('Behind',E('clear way')+.35,V(5,200,100))],
i2=[S('Where two',E('clear way')+.35,V(5,190,150)),(None,B('windows')+.36,E('windows'),F,5)],
i3=[("There's no",B('title'),E('title'),F,5),("so I'm",B('scale bar'),A('scale bar','i:S',1),F,5),("It's six",A('scale bar','i:S',1),E('scale bar'),F,5)],
j1=[('Save it',B('clean'),E('save'),F,5),('You can','*',0,F,0)],
j2=[('So it','*',0,F,0),('Whoever','*',0,V(4,160,75),0),('and then','*',0,F,0)])
