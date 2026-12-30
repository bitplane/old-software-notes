# display only: put the parts' geometry into Top so the whole drawing shows in its own colours (never saved over bell.mi)
from xd import *; import time
for k in range(2): cmds('EDIT_PART TOP','SMASH_SUBPART ALL','CONFIRM','END'); time.sleep(1)
