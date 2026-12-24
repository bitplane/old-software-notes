"""tdata.py [text] [plan] - makes the drawing of a few words, and exports, plots, prints and opens again the film's drawings"""
import sys
from icad import *
def words(h):
    h.zoom((.35,.2),(8.3,5.9))
    for _ in range(3):
        if '0.25' in h.bar(): break
        h.menu('options',8,0); time.sleep(1.2)
    h.view(); assert '0.25' in h.bar(),h.bar()
    h.text(1,5.25,'DOOR'); h.text(1,4.5,'TWO'); h.key('Return'); h.type('LINES'); time.sleep(.3)
    size=lambda w,g: (h.tool('textsize'),h.two((7,1),(7+w,1+g)))
    size(.25,.5); h.text(3,5.25,'DESK'); size(.5,1); h.text(1,2.75,'TALL'); size(1,.5); h.text(3.5,3,'WIDE'); size(.25,.5); h.text(1,1,'TURN'); h.group((.75,.75),(2.5,1.75))
awake(1); h=Icad(speed=1.8); S=D+'/shots/'; pic=lambda n: grab().crop((OX,OY,OX+640,OY+400)).save(S+n+'.png')
def out(h,n): h.rclick(320,250); h.adraw(n+'.adraw'); h.plot(n+'.hpgl'); h.prnt(n+'.prn')
def openit(h,n): h.restore(); time.sleep(1); h.menu('options',4); time.sleep(1); h.menu('project',1); h.fileok(n+'.cad'); time.sleep(1.5); h.goto(620,396); time.sleep(.3); pic('open-'+n)
try:
    if 'text' in sys.argv:
        h.fresh(); words(h); pic('words'); h.edit('rotate',1); h.c(1.5,1.25,1,False); time.sleep(.4); pic('words-ask'); h.click_(); time.sleep(1); pic('words-turned'); h.rclick(320,250); h.saveas('text.cad'); out(h,'text'); print('text ok',flush=True); openit(h,'text')
    if 'plan' in sys.argv:
        for n in 'bedroom','firsttry': openit(h,n); out(h,n); pic('after-'+n); print(n,'ok',flush=True)
        h.restore(); h.menu('part',0); h.fileok('chair.prt'); h.c(5,3,1,False); time.sleep(.5); pic('open-chair'); print('chair ok')
    if 'again' in sys.argv:
        for n in 'text','bedroom': openit(h,n); print(n,'opened',flush=True)
        print('print',h.prnt('bedroom.prn'),flush=True); pic('after-print')
        h.restore(); h.menu('part',0); h.fileok('chair.prt'); h.c(5,3,1,False); time.sleep(.5); pic('open-chair'); print('chair ok')
finally: h.close(); awake(0)
