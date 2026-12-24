# the tower, part 3: materials, saving and export, the view, shading. follows s3 at once
exec(open(D+'/scenes/inc.py').read()); record('s4')
mark('k1'); click(513,674,after=.7); key('ctrl+i',after=1.2); mark('k1.1'); wait(.1); mark('k1.2'); click(250,266,after=.5)
for c in 'cccc': key(c,after=.25)
wait(.2); mark('k1.3'); key('Return'); wait(.8)
mark('k2'); mat(585,228,'r'); mat(745,517,'r',439); mark('k2.1'); mat(780,612,'o'); wait(.3); shot('k3')
click(317,117,after=.7); click(950,350,after=.5); shot('k4')
mark('l1'); key('ctrl+s',after=1.6); typ('tower'); wait(.4); mark('('); key('Return'); wait(1.6); key('ctrl+shift+r'); wait(1.7); mark(')'); wait(.5); shot('l1b')
mark('l2'); click(20,37,after=1); move(40,289,.4); click(40,289,after=1.9); shot('l2'); key('Return'); wait(1.8); mark('l2.1'); click(532,376,after=1.4); shot('l2b'); wait(.4); mark('l2.2'); key('Escape'); wait(.3); click(585,412,after=.8); 
mark('m1'); key('y',after=.8); mark('m1.1'); drag(640,450,720,415); wait(.6); shot('m1a'); key('Return'); wait(.5); FIT(); wait(.6); shot('m1')
mark('m2'); click(119,37,after=.5); click(160,117,after=1.2); click(32,328); wait(.2); mark('m2.1'); click(33,174); wait(.6); shot('m2a'); click(233,265); wait(.3); mark('('); move(870,745); wait(13); mark(')'); wait(.5); mark('m3'); wait(1.5); shot('m2')
end('s4')
