import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from w import *
shutil.copy('unpack/cadpak-64_s1[abacus_1987].g64','f.g64')
start(disk='f.g64')
wait(r'mall',300); k('s',3)
for i in range(3): k('{R}',4)
k('{R}',5); menu('boot'); shot('boot'); mon('attach "%s/w4.d64" 9'%W); show('boot'); pause(); print('BOOTED',flush=True)
