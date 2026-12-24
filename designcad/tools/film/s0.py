# prep, not filmed: run right after a start. Closes the tip, sets the folder, the bars and the colour strip
exec(open(D+'/scenes/inc.py').read())
wait(1.5); click(649,490,after=1.5)
def flat(): return subprocess.run(['import','-window','root','-crop','1x1+90+97','-depth','8','rgb:-'],capture_output=True).stdout==b'\xff\xff\xff'
print('flat at start',flat())
if not flat(): click(444,61,after=2); print('flat now',flat())
click(300,300); key('v'); wait(.6); click(300,300,after=.4); click(400,300,after=.4); key('Return'); wait(.8)
click(68,61,after=2); typ('c:'); typ('\\drawings\\x'); wait(.3); key('Return'); wait(1.5); shot('s0a')
key('q',after=1.2); click(400,280); click(328,280); click(400,324); click(328,324); wait(.3); shot('s0b')
dbl(586,499); typ('2'); wait(.3); shot('s0f'); click(454,621,after=1.5); click(15,421,after=1.5); key('ctrl+n'); wait(2); shot('s0c')
click(224,37,after=.6); click(255,151,after=1.2); click(155,107,after=.8); click(40,177,after=.6); click(16,196); click(16,220); wait(.4); shot('s0d'); esc(2); wait(.6); move(500,755); wait(.4); shot('s0e')
