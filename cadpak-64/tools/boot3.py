import sys,os,time,subprocess; sys.path.insert(0,os.path.dirname(__file__)); from r3 import *
import shutil
os.chdir(W); shutil.copy('unpack/cadpak-64_s1[abacus_1987].g64','f.g64')
if not os.path.exists('r3.d64'): subprocess.run(['c1541','-format','data,02','d64','r3.d64'],check=True,stdout=subprocess.DEVNULL)
start(disk='f.g64')
wait(r'mall',200); k('s',3)
for i in range(3): k('{R}',4)
k('{R}',5); menu('boot'); log('boot')
mon('attach "%s/r3.d64" 9'%W); cmd('di',5); k('u',4); k('9{R}',5); log('unit9'); f1(); print('BOOTED',flush=True)
