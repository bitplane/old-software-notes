import os;exec(open(os.path.expanduser('~/work/easy-draft-data/pre.py')).read())
P=(64,160),(192,160); Q=(64,224),(192,224)
def fresh(c=15): s.new(); s.color(c)
def width(w): s.option('WALLS'); s.asks(); s.choose(w); time.sleep(.6); s.ready()
def BASE(): fresh(); s.at(*P)
def COLOR4(): fresh(4); s.at(*P)
def DOTTED(): fresh(30); s.at(*P)
def BOARD15(): fresh(); width('BOARD 1'); s.at(*P); width('SINGLE')
def BOARDDOT(): fresh(30); width('BOARD 1'); s.at(*P); width('SINGLE')
def TWO(): fresh(); s.at(*P); s.at(*Q)
def ERASE2(): s.load('TWO'); s.option('ERASE'); time.sleep(.5); s.at((48,208)); s.move(208,240); time.sleep(.4); s.tap(hold=.12); time.sleep(.8); s.ready()
def UNDO2(): s.load('TWO'); s.option('UNDO'); time.sleep(1.2); s.ready()
def CIRC(): fresh(); s.circ(1); s.at((320,240),(384,240))
def MARKS(): s.load('CIRC'); s.circ(3); time.sleep(1); s.ready()
def CIRCDOT(): fresh(30); s.circ(1); s.at((320,240),(384,240))
def ARC(): fresh(); s.circ(2); s.at((320,240),(384,240),(320,176))
def OBJ():
    fresh(); s.at((160,160)); s.objf('START'); s.type('SQ'); s.key('Return'); time.sleep(1); s.ready(); s.option('CONN'); s.at((224,160),(224,224),(160,224),(160,160)); s.option('CONN'); s.objf('STOP')
def OBJMOVE(): s.load('OBJ'); s.objf('MOVE'); s.find('SQ'); time.sleep(1); s.at((320,160)); time.sleep(1); s.ready()
def OBJTURN(): s.load('OBJ'); s.objf('ROTATE'); s.find('SQ'); s.ask('DEGREES'); s.type('90'); s.key('Return'); time.sleep(1); s.ready()
def OBJHIDE(): s.load('OBJ'); s.objf('HIDE'); s.find('SQ'); time.sleep(1); s.ready()
def OBJCOPY(): s.load('OBJ'); s.objf('COPY'); s.find('SQ'); time.sleep(1); s.at((320,160)); time.sleep(1); s.ready()
def OBJCOL(): s.load('OBJ'); s.objf('CHANGE'); s.find('SQ'); time.sleep(.8); s.dial('COLOR = 4',lambda:line(0,None,0,24).strip(),36); time.sleep(1); s.ready()
def OBJREM(): s.load('OBJ'); s.objf('REMOVE'); s.find('SQ'); time.sleep(1); s.ready()
ORDER=[BASE,COLOR4,DOTTED,BOARD15,BOARDDOT,TWO,ERASE2,UNDO2,CIRC,MARKS,CIRCDOT,ARC,OBJ,OBJMOVE,OBJTURN,OBJHIDE,OBJCOPY,OBJCOL,OBJREM]
def run(order):
    names=[f.__name__ for f in order]; i=names.index(sys.argv[1]) if len(sys.argv)>1 else 0
    for f in order[i:]:
        try: f(); done(f.__name__)
        except Exception as e: print('PROBLEM in',f.__name__,repr(e)); fail(); break
if __name__=='__main__': run(ORDER); s.close()
