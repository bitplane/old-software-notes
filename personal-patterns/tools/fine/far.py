from drive import *
def zoom(y): click(500,400, button=3); click(552, y); time.sleep(0.8)
def far(name, frm, to, n):
    open_empty(); zoom(412)
    tool('line'); drag([(550,400),(600,400)], step=20)
    tool('pan')
    for i in range(n): drag([frm, to], step=30, pause=0.01)
    shot(name+'-pan')
    tool('line'); drag([(500,350),(600,450)], step=20)
    picture(name); save(name)

far('far-minus', (370,200), (730,590), 27)
