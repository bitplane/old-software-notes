click(355,247,1); idle(); sv('DEL1')
op('TWOB','GROUP1',lambda:select(0),group=True)
new(); block('AAA',-16,-4,-8,4); sv('ONLYA')
new(); block('BBB',8,-4,16,4,col=2); sv('ONLYB')
load('ONLYA.3D'); menu('File','Merge'); fsel('ONLYB.3D'); shot('merge1'); sv('MERGED')
load('ONLYA.3D'); menu('File','Merge',wait=False); time.sleep(1); 
for i in range(12): key('BackSpace')
typ('ONLYA.3D'); key('Return'); time.sleep(3); shot('clash')
