"""The drawing, step by step, logged for the edit.  film.py OUTDIR [first scene]"""
import ui
from ui import *
from PIL import Image
RED=(220,30,20);BLK=(50,50,50);GRN=(20,140,50);YEL=(240,190,30)
def s_view(): cue('view'); view(120,180,210); C(861,233)
def s_wheel():
    cue('wheel'); axis('y'); base(); M(225,260,86.5); C(492,359); fields(612,(213,),(1400,)); C(598,479)
    cue('place'); fields(558,(307,324,342),(-4200,-2600,2400)); C(563,382)
    cue('pick'); pick('right'); paint(*RED)
    cue('thick'); exset(None,800,None); extrude()
def s_clone():
    cue('clone'); esc(); selall(); chk('sel'); clset(4200,None,None); clone(); clone(); click(360,450,3)
    cue('six'); selall(); clset(0,4400,None); clone(); click(360,450,3); chk('six')
def s_frame():
    cue('frame'); rect(13000,0,1000,0,-1800,1500); pick('right'); paint(*BLK); exset(None,3600,None); extrude(); esc()
def s_cab():
    cue('cab'); rect(4500,0,5000,-3750,-2200,-1500); pick('top'); paint(*YEL); exset(None,4400,None); extrude(); esc()
def s_roof():
    cue('roof'); rect(5700,0,500,-3750,-2700,-4250); pick('top'); paint(*RED); exset(None,5400,None); extrude(); esc()
def s_window():
    cue('window'); rect(2400,0,1800,-3750,-2300,-2500); pick('top'); paint(*BLK); esc()
def s_boiler():
    cue('boiler'); arc('x',1500,-1500,0,-500); pick('top',small=True); paint(*GRN); exset(7500,0,None); extrude(); esc()
def s_lamp():
    cue('lamp'); arc('x',500,6000,0,-500); pick(at=(285,334),small=True); paint(*YEL); exset(400,None,None); extrude(); esc()
def s_chimney():
    cue('chimney'); arc('z',550,4700,0,-1900); pick('left',small=True); paint(*BLK); exset(0,0,-2000,160,160,None); extrude(); esc()
def s_dome():
    cue('dome'); arc('z',750,1500,0,-1850); pick('left',small=True); paint(*YEL); exset(None,None,-900,50,50,None); extrude(); esc()
def s_light():
    cue('light'); rect(2000,0,2000,6000,-9999,-8500); pick('bottom'); light(); press('Escape')
def s_fill():
    cue('fill'); M(610,560,204); C(128,65); C(128,79); C(308,293)
def s_show():
    cue('show'); menu(225,260,269); watch(45); cue('look'); still()
def s_save():
    cue('back'); M(93,150,329); time.sleep(1); still()
    cue('save'); M(150,130,106); click(153,118); click(323,266); put('engine.4d',16); click(358,284); time.sleep(3); still(); chk('save')
def s_turn():
    cue('turn'); M(225,260,258); fields(354,(114,132,148),(360,24,24)); click(284,164); put('Results:engine.anim',18); click(246,182)
    mv((349,227)); time.sleep(.4); a=save(grab()); x('mousedown',1); time.sleep(.16); x('mouseup',1); ev('click',p=[349,227],b=1,ptr=a)
    cue('walk'); mv((900,570)); watch(45); still()
S=[s_view,s_wheel,s_clone,s_frame,s_cab,s_roof,s_window,s_boiler,s_lamp,s_chimney,s_dome,s_light,s_fill,s_show,s_save,s_turn]
if __name__=='__main__':
    for i,f in enumerate(S):
        if i<int(sys.argv[2] if len(sys.argv)>2 else 0) or i>int(sys.argv[3] if len(sys.argv)>3 else 99): continue
        if i and not ui.EVER: ui.EVER.update(ui.dark(Image.open(f'{ui.W}/amiga/shots/f{i-1:02d}.png').convert('RGB')))
        ui.rec(f'{sys.argv[1]}/{i:02d}'); f(); shot('f%02d'%i); print(f.__name__,time.strftime('%T'),flush=True)
