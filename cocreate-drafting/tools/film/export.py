# after a restart: reopen the two saved drawings, take their pictures, write the other formats, load each export back
import os,time,sys; from xd import *
S=os.path.dirname(os.path.abspath(__file__))+'/../td/'; os.makedirs(S,exist_ok=True)
clear=['EDIT_PART TOP','DELETE ALL','CONFIRM','END']
def shot(n):
    move(1000,650); time.sleep(.5); settle(1,8); save(S+n+'.png')
def load(f,n):
    cmds(*clear,f'LOAD "{f}"'); time.sleep(2); settle(1,10); cmds('WINDOW FIT','END'); shot(n)
if sys.argv[1]=='out':
    load('clapper.mi','clapper')
    load('bell.mi','bell')
    for c in ['STORE DXF ALL DEL_OLD "bell.dxf"','STORE DWG ALL DEL_OLD "bell.dwg"','STORE IGES ALL DEL_OLD "bell.igs"','STORE ALL DEL_OLD "bellc.mi"']:
        cmds(c); time.sleep(6); settle(1,10)
else:
    for f,n in [x.split(':') for x in sys.argv[2:]]: load(f,n)
