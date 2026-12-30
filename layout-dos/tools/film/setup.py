#!/usr/bin/env python3
# makes the blank plan file the film starts from: new plan, leave, reopen, 640x480, leave
import sys, os, time, subprocess, glob
sys.path.insert(0, os.path.dirname(__file__)); from tk import *
rig = lambda *a: subprocess.run(['bash', W + '/tools/rig.sh', *a], check=True, timeout=40)
rig('start', 'shop'); time.sleep(3); s = Session()
def t(v, w=1.2):
    x('type', '--delay', 90, '--', v); x('key', 'Return'); time.sleep(w)
def k(v, w=.8):
    x('key', '--delay', 90, v); time.sleep(w)
t('layout', 3); t('1'); k('Escape'); k('y', 2)
t('layout', 3); t('1'); t('1'); k('t'); k('v'); k('2'); k('Return', 1.5); s.grab().save(W + '/probe/setup.png'); k('Escape'); k('Escape'); k('y', 2)
rig('stop')
f = glob.glob(W + '/hd/shop/*.LY4'); print(f, open(f[0], 'rb').read()[108:112])
import shutil; shutil.copy(f[0], W + '/tools/blank.ly4'); open(W + '/tools/blank.name', 'w').write(os.path.basename(f[0])[:-4])
