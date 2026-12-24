#!/bin/bash
# (re)starts the PC and T-Square, user 1
cd ~/tmp/t-square-learn; BOOT=8 ./up "date 03/15/1991;tsquare" >/dev/null; ./p <<'P'
s.button(1,1); time.sleep(.1); s.button(1,0); time.sleep(.5)
s.type('1\n'); time.sleep(1.5); s.type('tsquare\n'); time.sleep(5); s.still(1)
if 'error' in ' '.join(text()): s.key('space'); s.still(1)
print('notice' if s.nag() else say()); s.press(3); time.sleep(.4); s.press(1); time.sleep(.4); s.x,s.y=320,240; s.sync()
shot('start')
P
