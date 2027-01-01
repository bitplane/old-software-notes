exec(open('r3.py').read())
def catcopy(x,y): c(314,307,least=2.5); r.click(x,y,b=3,least=3.0); c(x+50,y+135,least=2)
def paste(): c(523,84,least=2.5)
def put(l="5'", t="10'", w="3'3\"", h="6'3\""):
    paste(); std(); field(STD['Left'], l); field(STD['Top'], t)
    if w: field(STD['Width'], w)
    if h: field(STD['Height'], h)
def once(x=154, y=215, **k):
    def f(): catcopy(x,y); put(**k); shot('sym-panel')
    return f
def op(name):
    def f(): catcopy(154,215); put(); fmt(name)
    return f
def twice(): catcopy(154,215); put(); put(l="20'")
def nested(): 
    catcopy(154,215); put(); draw('rect',15,10,20,15); r.drag(X(2),Y(6),X(25),Y(25), steps=4, least=.6); fmt('group')
def ungrp(): catcopy(154,215); put(); fmt('ungroup')
R = {'symbol-twin-bed': once(), 'symbol-twin-bed-twice': twice, 'symbol-scaled-uneven': once(w="10'", h="4'"),
 'symbol-rotate-right': op('rright'), 'symbol-flip-h': op('fliph'), 'symbol-flip-v': op('flipv'), 'symbol-grouped-with-rect': nested,
 'symbol-ungrouped': ungrp, 'symbol-chair': once(79,295,w="2'",h="2'"), 'symbol-round-table': once(79,215,w="4'",h="4'")}
