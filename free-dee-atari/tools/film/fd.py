"""fd.py - Free_Dee's menus and dialogs, by mouse, on top of hand.py. Positions are Atari screen pixels."""
from hand import *
TITLE = dict(File=55, View=95, Move=135, Draw=175, DefBlock=230, MovBlock=302, Cursor=368, Varia=420)
ITEM = {'Load':('File',0),'Save':('File',1),'Editable':('File',3),
 'Plan':('View',0),'Elevation':('View',1),'Lateral':('View',2),'Perspective':('View',3),
 'Centre':('Move',0),'Yaw':('Move',3),'Pitch':('Move',5),'MoveModel':('Move',10),
 'Visible':('Draw',2),'Invisible':('Draw',3),'Circle':('Draw',5),'List':('Draw',8),
 'Begin':('DefBlock',0),'End':('DefBlock',1),'Unmark':('DefBlock',3),
 'CopyBlock':('MovBlock',1),
 'Nearest':('Cursor',0),'CentreCursor':('Cursor',1),'Position':('Cursor',2),
 'Variables':('Varia',0)}
class FD(Hand):
    log = None
    def key(self, s, after=.12):
        if self.log is not None: self.log.append((self.frame(), 'key', s))
        super().key(s, after)
    def menu(self, item, look=.35, after=.5):
        t, i = ITEM[item]; x = TITLE[t]
        px, py = self.pos()
        self.move(x, 40, None if abs(px-x) > 5 or abs(py-40) > 5 else .1); self.move(x, 8, .22); self.wait(look)
        self.click(x + 25, 27 + 16*i, t=.3 + .025*i, rest=.25); self.wait(after)
    def keys(self, s, gap=.05):
        for k in s.split():
            n, _, k2 = k.partition('*')
            if k2:
                for _ in range(int(n)): self.key(k2, gap)
            else: self.key(k, gap)
    def field(self, text, gap=.09):
        self.key('Escape', .15); self.type(text, gap)
    def position(self, x, y, z, menu=True, plus=False):
        if menu: self.menu('Position', after=.7)
        else: self.key('g', .9)
        for i, v in enumerate((x, y, z)):
            if i: self.key('Tab', .15)
            if v is not None: self.field(str(v))
        if plus:
            for y0 in (137, 185, 233): self.click(281, y0, rest=.05)
        self.wait(.3); self.click(395, 289); self.wait(.8)
