import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import drive as D
D.rec('reh'); C=D.C; D.home()
D.key('space'); C.wait(4); D.typ('PORCH'); D.key('Return'); C.wait(3); D.typ('Y'); C.wait(5); D.stop()
