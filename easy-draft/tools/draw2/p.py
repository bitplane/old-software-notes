import os;exec(open(os.path.expanduser('~/work/easy-draft-data/h.py')).read().split("ORDER=[ZOOMED")[0])
def square(): fresh(4); s.at((96,96)); s.option('CONN'); s.at((224,96),(224,224),(96,224),(96,96)); s.option('CONN')
def fill(): s.paint(14,(160,160)); time.sleep(1.5); note('fill'); s.at((160,160)); s.ready()
def BOX(): square()
def BOXFILL(): square(); fill()
def BOXFILL2(): square(); s.color(2); s.at((320,96),(320,224)); s.color(4); fill()
def NOPAINT(): s.load('BOXFILL'); s.option('NO PAINT'); time.sleep(1.5); s.ready()
for n in sys.argv[1:]:
    f=globals()[n]
    try: f(); done(n)
    except Exception as e: print('PROBLEM in',n,repr(e)); fail(); break
s.close()
