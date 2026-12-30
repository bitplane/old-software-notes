"""After a restart: open the saved project, keep pictures, export object01 in the four export formats."""
from rec import *
restart(); redraw(); openf('mailbox.an8'); redraw(); snap('v-open')
for i,ext in enumerate(['3ds','obj','vtx','c']):
    cmd(3003); time.sleep(1); click(319,247)
    for _ in range(i): key('Down')
    key('Return'); time.sleep(.3); click(196,218); key('ctrl+a'); typ('C:\\a8\\mailbox.'+ext); key('Return'); time.sleep(1.5)
r=Rec('V'); r.menu('Mode','Scene'); r.kind='scene'; r.menu('View','Camera'); redraw(); snap('v-scene')
