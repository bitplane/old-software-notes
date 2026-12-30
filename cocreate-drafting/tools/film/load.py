from xd import *; import time
cmds('!Escape','!Escape'); cmds('LOAD "C:\\bell\\bell.mi"'); time.sleep(3); settle(1,8); cmds('WINDOW TWO_PTS -260,-45 370,267','END'); save('../td/loaded.png')
exec(open('smash.py').read()); cmds('!Escape'); move(420,300); settle(1,5); save('../td/smash.png')
