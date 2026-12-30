import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import drive as D
C=D.C
D.rec('reh'); D.home(); D.key('space'); C.wait(4); D.typ('SHOW'); D.key('Return'); C.wait(3); D.typ('Y'); C.wait(5)
def t(s,w):
    C.idle(20,10); D.typ(s); C.wait(w)
t('LD',2); D.typ('PORCH'); D.key('Return'); C.wait(5); t('ZA',3); C.idle(60,60); D.move(590,385); C.idle(60,30); D.shot('reopened'); D.stop()
