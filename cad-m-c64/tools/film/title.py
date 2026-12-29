"the title screen, then the program's first screen, as frames for line a2"
import sys,os,time,json; sys.path.insert(0,'scripts')
import film; from film import *
b=Film(); b.load(os.getcwd()+'/main0.vsf'); time.sleep(1); b.cmd(0xaa); time.sleep(3); t=b.shot().tobytes(); b.png('title'); b.load(os.getcwd()+'/main_nd.vsf'); b.stick(); b.setirq(0x73ec); b.wait(.5)
r=Rec('raw/a2.raw')
for i in range(235): r.write(t)
b.rec=r; b.name='a2'; b.cue=[[0,'say','a2'],[0,'view',[160,-4,494]],[30,'view',[160,38,290]],[232,'view',[160,-4,494]]]; b.end=vlen('a2')+LINES['a2'][1]; b.held('cursor',[('up',.5)]); b.close()
