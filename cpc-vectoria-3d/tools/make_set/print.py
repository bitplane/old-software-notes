"""print.py NAME...: step lists p_NAME: load NAME after a fresh start and use impri (print) from the main menu."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from vg import S
for n in sys.argv[1:]:
    s=S(); s.boot(); s.load(n.lower())
    if n.startswith('SCENE'): s.nuobj(2); s.menu(7); s.menu(4,8); s.menu(6,6); s.snap('c'); s.text('o'); s.w(420); s.snap("printed")
    else: s.printscr()
    s.write('p_'+n)
