s.key('space'); s.until(MAIN); T=[time.time()]; SH=[]
def lap(n): t=time.time(); print(f'{n}: {t-T[0]:.0f} s',flush=True); T[0]=time.time()
def rows(n,R):
    s.say(3,'Edit section para'); s.say(1,'Enter section number'); s.say(n,'Current section'); s.say(4,'Enter index')
    for i,r in enumerate(R,1):
        for j,v in enumerate(r,1):
            if v is not None: s.say(f'{i}.{j} {num(v)}','Enter index')
    s.say('','Edit section para'); s.say('','Re-section hull')
s.say(2,'Re-section'); 
for x in 0,2.2,4.2: s.add(x)
lap('three sections')
s.say(4,'Specify where line'); s.say(2,'Specify where line'); s.say(0,'Re-section'); lap('one more line')
rows(1,[(.35,.6),(.12,.15,None,.5),(0,-.08,None,.5)]); lap('stem')
rows(2,[(.65,.42),(.5,0,None,.5),(0,-.14,None,.1)]); lap('middle')
rows(3,[(.45,.5),(.33,.15,None,.5),(0,.02,None,.1)]); lap('stern')
s.save('SKIFF3'); lap('save'); s.ortho(2); shot('a'); time.sleep(1.5); s.key('space'); lap('three views')
s.main(); s.say(2,'Re-section'); s.say(9); s.until('Press RETURN'); s.say('','Perform re-sec'); s.say(1,'number of sections'); s.say(11,'New stations'); s.say(3); time.sleep(1.2); s.say(0,'Re-section hull'); lap('re-section')
s.main(); s.ortho(2,wl=5,butt=3,diag=2); shot('b'); time.sleep(1.5); s.key('space'); lap('three views again')
s.main(); s.say(4,'(0 - 8)'); 
for k,v in (3,220),(4,2.2),(5,.3): s.say(k,'nter required'); s.say(v,'(0 - 8)')
s.say(7,'Press any key'); print('\n'.join(text())); time.sleep(2); s.key('space'); s.until('(0 - 8)'); lap('float it')
s.main(); s.save('SKIFF'); lap('save')
s.say(3,'(0-5)'); s.say(1,'(0 - 12)'); s.say(1); time.sleep(.4); s.say(35,'(0 - 12)'); s.say(2); time.sleep(.4); s.say(90); time.sleep(.3); s.say(300,'(0 - 12)'); s.say(10); time.sleep(1.5); shot('c'); lap('perspective')
s.key('space'); s.main(); s.say(1,'Enter your'); s.say(5); time.sleep(.5); s.say('SKIFF.OFF'); time.sleep(.5); s.say('.1'); time.sleep(.5); lap('offsets for the builder'); show()
